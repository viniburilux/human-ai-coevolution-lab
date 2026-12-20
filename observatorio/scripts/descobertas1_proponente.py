#!/usr/bin/env python3
"""Proponente de relacoes inesperadas, rodada de descobertas 1 (2026-12-20).
So dados ja baixados em ../ . Nenhuma base empilhada com outra.
Descritivas e correlacoes simples; quadrantes por tercis salvo indicacao.
"""
import json, glob, os
from pathlib import Path
import numpy as np, pandas as pd
from scipy import stats

BASE = Path(os.environ.get("OBS_DADOS", Path(__file__).resolve().parent.parent / "dados-locais"))
OUT = Path(__file__).resolve().parent.parent / "resultados-descobertas1-proponente.json"
R = {}

def corr(d, a, b):
    x = d[[a, b]].dropna()
    r, p = stats.pearsonr(x[a], x[b])
    return {"r": round(float(r), 3), "p": float(p), "n": int(len(x))}

def grp(d, mask, cols):
    s = d[mask]
    return {"n": int(len(s)), **{c: (round(float(s[c].mean()), 3) if s[c].notna().any() else None) for c in cols}}

def tert(s):
    return s.quantile([1/3, 2/3]).tolist()

# ---------------------------------------------------------------- LIU
FREQ = {"从不":1,"很少":2,"偶尔":3,"有时":4,"经常":5,"总是":6}
C5 = {"完全不同意":1,"比较不同意":2,"不确定":3,"比较同意":4,"完全同意":5}
C6 = {"完全不同意":1,"基本不同意":2,"有点不同意":3,"有点同意":4,"基本同意":5,"完全同意":6}
DIAS = {"每周1天及以下":1,"每周2–3天":2,"每周4–5天":3,"几乎每天":4}
df = pd.read_excel(BASE/"liu_2026/P2_Deidentified_Survey_Data_801.xlsx", sheet_name="Data")
cb = pd.read_excel(BASE/"liu_2026/P2_Deidentified_Survey_Data_801.xlsx", sheet_name="Codebook")
df.columns = list(cb["variable"])[:len(df.columns)]
q = lambda *ns: [f"Q{n:02d}" for n in ns]
def indice(cols, mapa, inverter=()):
    b = df[cols].replace(mapa).apply(pd.to_numeric, errors="coerce")
    for c in inverter: b[c] = (max(mapa.values())+1) - b[c]
    return b.mean(axis=1)
# G69..G76: chave presumida pelo conteudo: verdadeiras G1,G4,G6,G8 (Q69,Q72,Q74,Q76)
verd = q(69,72,74,76); fals = q(70,71,73,75)
diz_verdade = lambda cols: (df[cols] == "真实").mean(axis=1)
liu = pd.DataFrame({
    "uso": indice(q(10,11,12,15,16,17), FREQ),
    "uso_tarefa": indice(q(10), FREQ), "uso_exame": indice(q(15), FREQ),
    "uso_aprender_conceitos": indice(q(16), FREQ), "uso_projeto": indice(q(12), FREQ),
    "dependencia": indice(q(*range(49,69)), C6),
    "dep_saliencia": indice(q(49,50,51,52,53), C6),
    "dep_abstinencia": indice(q(54,55,56,57,58), C6),
    "dep_humor": indice(q(59,60,61,62), C6),
    "dep_conflito": indice(q(63,64,65,66,67,68), C6),
    "julgamento": indice(q(*range(83,89)), C5),
    "verificacao": indice(q(35,36,37,38,39), C5),
    "letramento": indice(q(*range(18,30)), C5, inverter=q(19,22,28)),
    "eco_camara": indice(q(*range(77,83)), C5),
    "dias": df["Q07"].replace(DIAS).pipe(pd.to_numeric, errors="coerce"),
    "discernimento_G": diz_verdade(verd) - diz_verdade(fals),  # -1 a 1, tipo d-prime simples
    "acerto_G_presumido": (diz_verdade(verd) + (1-diz_verdade(fals))) / 2,
    "tendencia_dizer_verdade": diz_verdade(verd+fals),
})
cols = ["letramento","verificacao","uso","dias","discernimento_G","acerto_G_presumido",
        "eco_camara","dep_saliencia","dep_abstinencia","dep_humor","dep_conflito","dependencia","julgamento"]
dlo, dhi = tert(liu.dependencia); jlo, jhi = tert(liu.julgamento)
R["liu_quadrantes_tercis"] = {
    "cortes": {"dependencia": [round(x,3) for x in (dlo,dhi)], "julgamento": [round(x,3) for x in (jlo,jhi)]},
    "dep_alta_julg_alto": grp(liu, (liu.dependencia>=dhi)&(liu.julgamento>=jhi), cols),
    "dep_alta_julg_baixo": grp(liu, (liu.dependencia>=dhi)&(liu.julgamento<=jlo), cols),
    "dep_baixa_julg_alto": grp(liu, (liu.dependencia<=dlo)&(liu.julgamento>=jhi), cols),
    "dep_baixa_julg_baixo": grp(liu, (liu.dependencia<=dlo)&(liu.julgamento<=jlo), cols),
    "pct_dep_alta_entre_julg_alto": round(float(100*(liu[liu.julgamento>=jhi].dependencia>=dhi).mean()),1),
    "pct_dep_alta_entre_julg_baixo": round(float(100*(liu[liu.julgamento<=jlo].dependencia>=dhi).mean()),1),
}
R["liu_discernimento_G"] = {f"{a}_x_{b}": corr(liu,a,b) for a,b in [
    ("discernimento_G","julgamento"),("discernimento_G","letramento"),("discernimento_G","dependencia"),
    ("discernimento_G","verificacao"),("discernimento_G","eco_camara"),("discernimento_G","uso"),
    ("tendencia_dizer_verdade","dependencia"),("tendencia_dizer_verdade","julgamento")]}
R["liu_discernimento_G"]["media_acerto_presumido"] = round(float(liu.acerto_G_presumido.mean()),3)
R["liu_discernimento_G"]["n"] = int(len(liu))
R["liu_finalidade_uso"] = {f"{a}_x_{b}": corr(liu,a,b) for a in
    ["uso_tarefa","uso_exame","uso_aprender_conceitos","uso_projeto"]
    for b in ["dependencia","julgamento","discernimento_G","verificacao"]}
# checagem de estrutura interna: cada item de letramento x acerto G total
acerto_total = sum(((df[c]=="真实") if c in verd else (df[c]=="虚假")).astype(float) for c in verd+fals)
liu["acerto_G_total_0_8"] = acerto_total
for n in range(18,30):
    c = f"Q{n:02d}"
    s = df[c].replace(C5).apply(pd.to_numeric, errors="coerce")
    if c in ("Q19","Q22","Q28"): s = 6-s
    liu[f"item_{c}"] = s
R["liu_checagem_estrutura_G"] = {
    "corr_cada_item_letramento_x_acerto_G": {f"Q{n:02d}": corr(liu, f"item_Q{n:02d}", "acerto_G_total_0_8") for n in range(18,30)},
    "distribuicao_acerto_0_8": {str(int(k)): int(v) for k,v in acerto_total.value_counts().sort_index().items()},
    "letramento_medio_por_acerto": {str(int(k)): round(float(v),3) for k,v in liu.groupby("acerto_G_total_0_8").letramento.mean().items()},
}
R["liu_subescalas_dep"] = {f"{a}_x_julgamento": corr(liu,a,"julgamento") for a in
    ["dep_saliencia","dep_abstinencia","dep_humor","dep_conflito"]}
R["liu_subescalas_dep"].update({f"{a}_x_discernimento": corr(liu,a,"discernimento_G") for a in
    ["dep_saliencia","dep_abstinencia","dep_humor","dep_conflito"]})

# ---------------------------------------------------------------- SHI
shi = pd.read_csv(BASE/"shi_2026/analysis_wide.tab", sep="\t")
p = pd.DataFrame({
    "O": shi[[f"O_{w}" for w in range(1,7)]].mean(axis=1),
    "P": shi[[f"P_{w}" for w in range(1,7)]].mean(axis=1),
    "C": shi[[f"C_{w}" for w in range(1,7)]].mean(axis=1),
    "B": shi[[f"B_{w}" for w in range(1,7)]].mean(axis=1),
    "dias": shi[[f"ai_days_{w}" for w in range(1,7)]].mean(axis=1),
    "volatilidade_O": shi[[f"O_{w}" for w in range(1,7)]].std(axis=1),
    "gpa_z": shi.gpa_z, "letramento_z": shi.ai_literacy_z, "stem": shi.stem, "ano": shi.year,
    "dO": shi.O_6-shi.O_1, "dP": shi.P_6-shi.P_1, "dC": shi.C_6-shi.C_1, "dB": shi.B_6-shi.B_1,
    "O1": shi.O_1, "P1": shi.P_1, "P6": shi.P_6, "B1": shi.B_1, "dias1": shi.ai_days_1,
    "ficou_onda6": shi.O_6.notna().astype(float), "n_waves": shi.n_waves,
})
tcols = ["dO","dP","dC","dB","P1","P6","O1","gpa_z","letramento_z","dias"]
R["shi_trajetorias_dO_onda1_6"] = {
    "queda_menor_que_-0.5": grp(p, p.dO < -0.5, tcols),
    "estavel_-0.5_a_0.5": grp(p, p.dO.between(-0.5,0.5), tcols),
    "subida_maior_que_0.5": grp(p, p.dO > 0.5, tcols),
    "subida_maior_que_1.5": grp(p, p.dO > 1.5, tcols),
}
olo, ohi = tert(p.O); plo, phi = tert(p.P)
rcols = ["O","P","B","C","dias","gpa_z","letramento_z","stem","ano","volatilidade_O"]
R["shi_delegador_resiliente_vs_vulneravel"] = {
    "cortes": {"O": [round(x,3) for x in (olo,ohi)], "P": [round(x,3) for x in (plo,phi)]},
    "O_alto_P_alto": grp(p, (p.O>=ohi)&(p.P>=phi), rcols),
    "O_alto_P_baixo": grp(p, (p.O>=ohi)&(p.P<=plo), rcols),
    "O_baixo_P_alto": grp(p, (p.O<=olo)&(p.P>=phi), rcols),
    "O_baixo_P_baixo": grp(p, (p.O<=olo)&(p.P<=plo), rcols),
}
acols = ["O1","P1","B1","dias1","gpa_z","letramento_z","stem","ano"]
R["shi_atrito"] = {
    "ficou_ate_onda6": grp(p, p.ficou_onda6==1, acols),
    "saiu_antes": grp(p, p.ficou_onda6==0, acols),
    "corr_n_waves": {c: corr(p,"n_waves",c) for c in acols},
}
R["shi_volatilidade"] = {f"volatilidade_O_x_{c}": corr(p,"volatilidade_O",c) for c in ["P","B","O","dP"]}

# ---------------------------------------------------------------- HAIID
h = pd.read_csv(BASE/"haiid/repo/haiid_dataset.csv", low_memory=False)
h["conselho_correto"] = h.advice > 0
h["discord"] = np.sign(h.response_1) != np.sign(h.advice)
h["adotou"] = np.sign(h.response_2) == np.sign(h.advice)
h["conf1"] = h.response_1.abs(); h["forca_conselho"] = h.advice.abs()
h["inicial_correta"] = h.response_1 > 0
err = h[h.discord & ~h.conselho_correto]
rows = []
for pid, s in h.groupby("participant_id"):
    e = err[err.participant_id == pid]; d = h[(h.participant_id==pid) & h.discord]
    f = s.iloc[0]
    rows.append({"pid": pid, "fonte": f.advice_source, "tarefa": f.task_name,
        "n_err_disc": len(e), "adocao_errada": e.adotou.mean() if len(e) else np.nan,
        "adocao_disc": d.adotou.mean() if len(d) else np.nan,
        "conf1_media": s.conf1.mean(), "acuracia_inicial": s.inicial_correta.mean(),
        "confianca_survey": f.survey_q3_trust_in_advice, "utilidade_survey": f.survey_q2_helpfulness_of_advice,
        "ia_na_vida": f.survey_q5_AI_in_life, "educacao": f.education, "idade": f.age,
        "programacao": 1.0 if str(f.programming_experience).lower().startswith("yes") else 0.0})
part = pd.DataFrame(rows)
pe = part[part.n_err_disc >= 3].copy()
R["haiid_participante_adocao_errada"] = {
    "n_participantes_min3_err_disc": int(len(pe)),
    "distribuicao": {"zero": int((pe.adocao_errada==0).sum()),
                     "entre_0_e_0.5": int(((pe.adocao_errada>0)&(pe.adocao_errada<0.5)).sum()),
                     "metade_ou_mais": int((pe.adocao_errada>=0.5).sum())},
    "correlacoes": {c: corr(pe,"adocao_errada",c) for c in
        ["conf1_media","acuracia_inicial","confianca_survey","utilidade_survey","ia_na_vida","educacao","idade","programacao"]},
    "por_fonte": {src: {"n": int(len(s)), "media_adocao_errada": round(float(s.adocao_errada.mean()),3),
                        "pct_zero": round(float(100*(s.adocao_errada==0).mean()),1)}
                  for src, s in pe.groupby("fonte")},
}
hcols = ["adocao_errada","conf1_media","acuracia_inicial","confianca_survey","ia_na_vida","educacao","idade"]
R["haiid_resiste_vs_segue_errado"] = {
    "resiste_zero": grp(pe, pe.adocao_errada==0, hcols),
    "segue_metade_ou_mais": grp(pe, pe.adocao_errada>=0.5, hcols),
}
# aprendizagem dentro da sessao: terco inicial vs final da ordem, so discordancia com conselho errado
h["terco"] = pd.cut(h.order_appearing_in_survey, bins=[-1,10,21,100], labels=["inicial","meio","final"])
err = h[h.discord & ~h.conselho_correto]
R["haiid_ordem_na_sessao_errado_disc"] = {}
for (src, t), s in err.groupby(["advice_source","terco"], observed=True):
    R["haiid_ordem_na_sessao_errado_disc"][f"{src}_{t}"] = {
        "n_interacoes": int(len(s)), "n_participantes": int(s.participant_id.nunique()),
        "adocao": round(float(s.adotou.mean()),3)}
# forca do conselho
disc = h[h.discord].copy()
disc["forca_bin"] = pd.cut(disc.forca_conselho, bins=[0,0.33,0.66,1.01], labels=["fraca","media","forte"])
R["haiid_forca_conselho_disc"] = {}
for (correto, b), s in disc.groupby(["conselho_correto","forca_bin"], observed=True):
    R["haiid_forca_conselho_disc"][f"correto={bool(correto)}_{b}"] = {
        "n": int(len(s)), "adocao": round(float(s.adotou.mean()),3),
        "conf1_media": round(float(s.conf1.mean()),3)}
# discriminacao da confianca inicial: conf quando acerta vs erra, por tarefa
R["haiid_confianca_discrimina_acerto"] = {}
for t, s in h.groupby("task_name"):
    R["haiid_confianca_discrimina_acerto"][t] = {
        "n": int(len(s)), "conf_quando_acerta": round(float(s[s.inicial_correta].conf1.mean()),3),
        "conf_quando_erra": round(float(s[~s.inicial_correta].conf1.mean()),3),
        "acuracia_inicial": round(float(s.inicial_correta.mean()),3)}

# ---------------------------------------------------------------- SONG
sdf = pd.read_excel(BASE/"song_2026/AI_chatbot_student_wellbeing_deidentified.xlsx")
def col(item): return sdf.iloc[:, item+6 if item <= 25 else item+20]
def mean_items(items, reverse=(), smax=None):
    parts = []
    for it in items:
        s = pd.to_numeric(col(it), errors="coerce")
        if it in reverse: s = (smax+1)-s
        parts.append(s)
    return pd.concat(parts, axis=1).mean(axis=1)
song = pd.DataFrame({
    "uso": mean_items(range(5,14)), "intensidade": mean_items(range(5,11)),
    "apego": mean_items(range(11,14)), "prefere_ia_desabafar": pd.to_numeric(col(7), errors="coerce"),
    "suporte": mean_items(range(14,26)),
    "solidao_sem_ia": mean_items([28,29,30,31,32,33], reverse=(30,32), smax=4),
    "autoeficacia": mean_items(range(36,46)),
    "bem_estar7": mean_items(range(46,53), reverse=(46,48,49,50), smax=6),
})
# plataformas companheiras: colunas 6..9 = Character AI, Replika, Zhumengdao, Xingye
song["plataforma_companheira"] = sdf.iloc[:, 6:10].max(axis=1)
R["song_apego_vs_intensidade"] = {f"{a}_x_{b}": corr(song,a,b) for a in ["intensidade","apego","prefere_ia_desabafar"]
                                  for b in ["solidao_sem_ia","autoeficacia","bem_estar7","suporte"]}
ulo, uhi = tert(song.uso); smed = song.suporte.median()
scols = ["uso","suporte","solidao_sem_ia","autoeficacia","bem_estar7","apego","intensidade"]
R["song_uso_alto_x_suporte"] = {
    "uso_alto_suporte_baixo": grp(song, (song.uso>=uhi)&(song.suporte<smed), scols),
    "uso_alto_suporte_alto": grp(song, (song.uso>=uhi)&(song.suporte>=smed), scols),
    "uso_baixo_suporte_baixo": grp(song, (song.uso<=ulo)&(song.suporte<smed), scols),
    "uso_baixo_suporte_alto": grp(song, (song.uso<=ulo)&(song.suporte>=smed), scols),
}
R["song_plataforma_companheira"] = {
    "usa": grp(song, song.plataforma_companheira==1, scols+["prefere_ia_desabafar"]),
    "nao_usa": grp(song, song.plataforma_companheira==0, scols+["prefere_ia_desabafar"]),
}

# ---------------------------------------------------------------- LOSADA
los = pd.read_csv(BASE/"losada_2026/datos.csv")
los = los.rename(columns={"W_DIA":"dependencia","X_CRE":"criatividade","M_EFI":"autoeficacia",
                          "Y_PS":"resolucao","C3_UDC":"frequencia","C2_RA":"rendimento"})
flo, fhi = tert(los.frequencia); alo, ahi = tert(los.autoeficacia)
R["losada_interacao"] = {
    "freq_distribuicao": {str(int(k)): int(v) for k,v in los.frequencia.value_counts().sort_index().items()},
    "dep_x_criat_freq_ate2": corr(los[los.frequencia<=2], "dependencia","criatividade"),
    "dep_x_criat_freq_3": corr(los[los.frequencia==3], "dependencia","criatividade"),
    "dep_x_criat_freq_4ou5": corr(los[los.frequencia>=4], "dependencia","criatividade"),
    "dep_x_criat_autoefic_baixa": corr(los[los.autoeficacia<=alo], "dependencia","criatividade"),
    "dep_x_criat_autoefic_alta": corr(los[los.autoeficacia>=ahi], "dependencia","criatividade"),
    "dep_x_autoefic_freq_4ou5": corr(los[los.frequencia>=4], "dependencia","autoeficacia"),
    "itens_DIA_x_criatividade": {f"DIA{i}": corr(los, f"DIA{i}", "criatividade") for i in range(1,7)},
    "itens_DIA_x_autoeficacia": {f"DIA{i}": corr(los, f"DIA{i}", "autoeficacia") for i in range(1,7)},
}
dlo2, dhi2 = tert(los.dependencia); clo, chi = tert(los.criatividade)
lcols = ["dependencia","criatividade","frequencia","autoeficacia","resolucao","rendimento"]
R["losada_quadrantes"] = {
    "dep_alta_criat_baixa": grp(los, (los.dependencia>=dhi2)&(los.criatividade<=clo), lcols),
    "dep_alta_criat_alta": grp(los, (los.dependencia>=dhi2)&(los.criatividade>=chi), lcols),
    "dep_baixa_criat_alta": grp(los, (los.dependencia<=dlo2)&(los.criatividade>=chi), lcols),
}

# ---------------------------------------------------------------- ADA modulos
ada = pd.read_csv(glob.glob(str(BASE/"ada_lovelace/*.csv"))[0], low_memory=False)
modulos = {"MP":"reconhecimento facial desbloquear aparelho","BC":"reconhecimento facial fronteira",
 "PS":"reconhecimento facial policiamento","WEL":"IA elegibilidade beneficios sociais",
 "JOB":"IA elegibilidade empregos","CAN":"IA risco de cancer","LOAN":"IA risco de emprestimo",
 "SMC":"anuncio segmentado produtos","SMP":"anuncio segmentado politica",
 "VASS":"assistente virtual smart speaker","VAH":"assistente virtual saude",
 "RVC":"aspirador robo","RCA":"robo assistente de cuidado","DC":"carro autonomo",
 "AW":"arma autonoma","CCR":"simulacao IA clima","VR":"simulacao IA educacao"}
def wpct(sub, mask):
    m = mask.notna(); s = sub[m]
    return round(float(100*(s.PV25_Weight*mask[m]).sum()/s.PV25_Weight.sum()),1) if m.sum() else None
R["ada_modulos"] = {}
for suf, rot in modulos.items():
    ben, con = ada[f"BENA_{suf}"], ada[f"CONA_{suf}"]
    opinou = ben.isin([1,2,3,4]) & con.isin([1,2,3,4])
    bloco = {"rotulo": rot, "n_opinou_ambos": int(opinou.sum()),
        "beneficio_pct": wpct(ada, ben.isin([1,2]).where(ben.isin([1,2,3,4]))),
        "preocupado_pct": wpct(ada, con.isin([1,2]).where(con.isin([1,2,3,4]))),
        "beneficio_e_preocupacao_juntos_pct": wpct(ada[opinou], (ben[opinou].isin([1,2]) & con[opinou].isin([1,2]))),
        "nem_beneficio_nem_preocupacao_pct": wpct(ada[opinou], (ben[opinou].isin([3,4]) & con[opinou].isin([3,4])))}
    if f"EXP_{suf}" in ada:
        exp = ada[f"EXP_{suf}"]
        for nome, m in [("com_exp", exp.isin([1,2])), ("sem_exp", exp==3)]:
            sub = ada[m]
            bloco[f"beneficio_{nome}_pct"] = wpct(sub, sub[f"BENA_{suf}"].isin([1,2]).where(sub[f"BENA_{suf}"].isin([1,2,3,4])))
            bloco[f"preocupado_{nome}_pct"] = wpct(sub, sub[f"CONA_{suf}"].isin([1,2]).where(sub[f"CONA_{suf}"].isin([1,2,3,4])))
            bloco[f"n_{nome}"] = int(m.sum())
    R["ada_modulos"][suf] = bloco

OUT.write_text(json.dumps(R, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(R, ensure_ascii=False, indent=2))
