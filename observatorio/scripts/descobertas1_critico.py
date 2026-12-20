#!/usr/bin/env python3
"""Agente critico e refutador, descobertas 1 do Observatorio do Human-AI Coevolution Lab.

Para cada achado publicado nas duas leituras, roda o teste que separa a leitura
original da explicacao alternativa mais forte: aquiescencia e autorrelato,
selecao e terceira variavel, artefato de instrumento, agrupamento por
participante, atrito, piso e teto de escala.

Uso: python3 critico.py   (le ../, grava critico.json ao lado)
Requer pandas, numpy, scipy, openpyxl. So agregados no JSON.
"""
import io
import json
import os
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

AQUI = Path(__file__).resolve().parent.parent
DADOS = Path(os.environ.get("OBS_DADOS", AQUI / "dados-locais"))


def r3(x):
    return None if x is None or (isinstance(x, float) and np.isnan(x)) else round(float(x), 3)


def corr(a, b, metodo="pearson"):
    d = pd.concat([pd.Series(a, dtype=float), pd.Series(b, dtype=float)], axis=1).dropna()
    if len(d) < 4:
        return {"r": None, "n": int(len(d))}
    if metodo == "spearman":
        r, p = stats.spearmanr(d.iloc[:, 0], d.iloc[:, 1])
    else:
        r, p = stats.pearsonr(d.iloc[:, 0], d.iloc[:, 1])
    z = np.arctanh(np.clip(r, -0.999, 0.999))
    se = 1 / np.sqrt(len(d) - 3)
    return {"r": r3(r), "p": float(p), "n": int(len(d)),
            "ic95": [r3(np.tanh(z - 1.96 * se)), r3(np.tanh(z + 1.96 * se))]}


def ols(y, X):
    """OLS simples. X: DataFrame de preditores (sem constante). Devolve coef padronizados."""
    d = pd.concat([pd.Series(np.asarray(y, dtype=float), name="_y"), X.reset_index(drop=True)], axis=1).dropna()
    yy = d["_y"].values
    Xm = d.drop(columns="_y")
    A = np.column_stack([np.ones(len(d)), Xm.values.astype(float)])
    beta, *_ = np.linalg.lstsq(A, yy, rcond=None)
    resid = yy - A @ beta
    dof = len(d) - A.shape[1]
    s2 = (resid @ resid) / dof
    cov = s2 * np.linalg.inv(A.T @ A)
    se = np.sqrt(np.diag(cov))
    out = {"n": int(len(d)), "r2": r3(1 - resid.var() / yy.var())}
    for i, nome in enumerate(Xm.columns):
        sd_x = Xm[nome].std()
        out[nome] = {
            "b": r3(beta[i + 1]),
            "beta_padronizado": r3(beta[i + 1] * sd_x / yy.std()) if sd_x > 0 else None,
            "p": float(2 * stats.t.sf(abs(beta[i + 1] / se[i + 1]), dof)),
        }
    return out


def parcial(a, b, controles):
    """Correlacao parcial de a e b dado o DataFrame de controles, via residuos."""
    d = pd.concat([pd.Series(np.asarray(a, dtype=float), name="a"), pd.Series(np.asarray(b, dtype=float), name="b"),
                   controles.reset_index(drop=True)], axis=1).dropna()
    A = np.column_stack([np.ones(len(d)), d.drop(columns=["a", "b"]).values.astype(float)])
    ra = d["a"].values - A @ np.linalg.lstsq(A, d["a"].values, rcond=None)[0]
    rb = d["b"].values - A @ np.linalg.lstsq(A, d["b"].values, rcond=None)[0]
    res = corr(ra, rb)
    res["controlando"] = list(controles.columns)
    return res


def welch(a, b):
    """Diferenca de medias a menos b, IC95, p e d de Cohen."""
    a = pd.Series(a, dtype=float).dropna(); b = pd.Series(b, dtype=float).dropna()
    dif = a.mean() - b.mean()
    se = np.sqrt(a.var(ddof=1) / len(a) + b.var(ddof=1) / len(b))
    t, p = stats.ttest_ind(a, b, equal_var=False)
    sp = np.sqrt(((len(a) - 1) * a.var(ddof=1) + (len(b) - 1) * b.var(ddof=1)) / (len(a) + len(b) - 2))
    return {"media_a": r3(a.mean()), "media_b": r3(b.mean()), "diferenca_a_menos_b": r3(dif),
            "ic95_diferenca": [r3(dif - 1.96 * se), r3(dif + 1.96 * se)],
            "d_cohen": r3(dif / sp), "p": float(p), "n_a": int(len(a)), "n_b": int(len(b))}


def alfa(itens):
    d = itens.dropna()
    k = d.shape[1]
    return r3(k / (k - 1) * (1 - d.var(ddof=1).sum() / d.sum(axis=1).var(ddof=1)))


def distribuicao(s, piso, teto):
    s = pd.Series(s, dtype=float).dropna()
    return {"media": r3(s.mean()), "dp": r3(s.std()), "assimetria": r3(stats.skew(s)),
            "pct_no_piso_ou_perto": r3(100 * (s <= piso + 0.5).mean()),
            "pct_no_teto_ou_perto": r3(100 * (s >= teto - 0.5).mean()),
            "min": r3(s.min()), "max": r3(s.max()), "n": int(len(s))}


def z(s):
    s = pd.Series(s, dtype=float)
    return (s - s.mean()) / s.std()


# --------------------------------------------------------------------- Liu
FREQ = {"从不": 1, "很少": 2, "偶尔": 3, "有时": 4, "经常": 5, "总是": 6}
CONCORD5 = {"完全不同意": 1, "比较不同意": 2, "不确定": 3, "比较同意": 4, "完全同意": 5}
CONCORD6 = {"完全不同意": 1, "基本不同意": 2, "有点不同意": 3, "有点同意": 4, "基本同意": 5, "完全同意": 6}
DIAS = {"每周1天及以下": 1, "每周2–3天": 2, "每周4–5天": 3, "几乎每天": 4}
HORAS = {"少于30分钟": 1, "30分钟–1小时": 2, "1–2小时": 3, "2–4小时": 4, "4小时以上": 5}


def liu():
    caminho = DADOS / "liu_2026" / "P2_Deidentified_Survey_Data_801.xlsx"
    df = pd.read_excel(caminho, sheet_name="Data")
    codebook = pd.read_excel(caminho, sheet_name="Codebook")
    df.columns = list(codebook["variable"])[: len(df.columns)]
    q = lambda *ns: [f"Q{n:02d}" for n in ns]

    def itens(cols, mapa, inverter=()):
        bloco = df[cols].replace(mapa).apply(pd.to_numeric, errors="coerce")
        teto = max(mapa.values()) + 1
        for c in inverter:
            bloco[c] = teto - bloco[c]
        return bloco

    dep_itens = itens(q(*range(49, 69)), CONCORD6)
    jul_itens = itens(q(*range(83, 89)), CONCORD5)
    p = pd.DataFrame({
        "uso": itens(q(10, 11, 12, 15, 16, 17), FREQ).mean(axis=1),
        "dependencia": dep_itens.mean(axis=1),
        "julgamento": jul_itens.mean(axis=1),
        "verificacao": itens(q(35, 36, 37, 38, 39), CONCORD5).mean(axis=1),
        "letramento": itens(q(*range(18, 30)), CONCORD5, inverter=q(19, 22, 28)).mean(axis=1),
        "dias": df["Q07"].replace(DIAS).pipe(pd.to_numeric, errors="coerce"),
        "horas": df["Q08"].replace(HORAS).pipe(pd.to_numeric, errors="coerce"),
        # Subescalas da dependencia: F1 saliencia, F2 abstinencia, F3 humor, F4 conflito.
        "dep_F1_saliencia": dep_itens[q(*range(49, 54))].mean(axis=1),
        "dep_F2_abstinencia": dep_itens[q(*range(54, 59))].mean(axis=1),
        "dep_F3_humor": dep_itens[q(*range(59, 63))].mean(axis=1),
        "dep_F4_conflito": dep_itens[q(*range(63, 69))].mean(axis=1),
        # Q64 e Q68 dizem, dentro da escala de dependencia, que pensar sozinho piorou.
        "dep_itens_dano_cognitivo_Q64_Q68": dep_itens[q(64, 68)].mean(axis=1),
        "dep_sem_Q64_Q68": dep_itens[[c for c in dep_itens.columns if c not in q(64, 68)]].mean(axis=1),
        # Proxies de aquiescencia: concordar com itens invertidos do letramento
        # (Q19, Q22, Q28 sao negacoes) e concordar em blocos sem relacao com o
        # achado (E institucional Q45 a Q48, H bolha Q77 a Q82).
        "aquiescencia_itens_invertidos": itens(q(19, 22, 28), CONCORD5).mean(axis=1),
        "concordancia_blocos_alheios": pd.concat(
            [z(itens(q(45, 46, 47, 48), CONCORD5).mean(axis=1)),
             z(itens(q(*range(77, 83)), CONCORD5).mean(axis=1))], axis=1).mean(axis=1),
        # Proporcao de "verdadeiro" nas 8 noticias G: estilo de resposta, sem gabarito.
        "prop_noticias_verdadeiras": (df[q(*range(69, 77))] == "真实").mean(axis=1),
    })
    saida = {
        "n": int(len(df)),
        "reproducao_dependencia_x_julgamento": corr(p.dependencia, p.julgamento),
        "parciais_dependencia_x_julgamento": {
            "controlando_letramento": parcial(p.dependencia, p.julgamento, p[["letramento"]]),
            "controlando_uso": parcial(p.dependencia, p.julgamento, p[["uso"]]),
            "controlando_dias_e_horas": parcial(p.dependencia, p.julgamento, p[["dias", "horas"]]),
            "controlando_letramento_e_uso": parcial(p.dependencia, p.julgamento, p[["letramento", "uso"]]),
            "controlando_aquiescencia_itens_invertidos": parcial(
                p.dependencia, p.julgamento, p[["aquiescencia_itens_invertidos"]]),
            "controlando_concordancia_blocos_alheios": parcial(
                p.dependencia, p.julgamento, p[["concordancia_blocos_alheios"]]),
            "controlando_letramento_uso_e_concordancia": parcial(
                p.dependencia, p.julgamento, p[["letramento", "uso", "concordancia_blocos_alheios"]]),
        },
        "aquiescencia_x_indices": {
            "itens_invertidos_x_dependencia": corr(p.aquiescencia_itens_invertidos, p.dependencia),
            "itens_invertidos_x_julgamento": corr(p.aquiescencia_itens_invertidos, p.julgamento),
            "blocos_alheios_x_dependencia": corr(p.concordancia_blocos_alheios, p.dependencia),
            "blocos_alheios_x_julgamento": corr(p.concordancia_blocos_alheios, p.julgamento),
            "prop_verdadeiras_x_dependencia": corr(p.prop_noticias_verdadeiras, p.dependencia),
            "prop_verdadeiras_x_julgamento": corr(p.prop_noticias_verdadeiras, p.julgamento),
        },
        "subescalas_dependencia_x_julgamento": {
            c: corr(p[c], p.julgamento) for c in
            ["dep_F1_saliencia", "dep_F2_abstinencia", "dep_F3_humor", "dep_F4_conflito",
             "dep_itens_dano_cognitivo_Q64_Q68", "dep_sem_Q64_Q68"]},
        "dependencia_x_verificacao_e_letramento": {
            "verificacao": corr(p.dependencia, p.verificacao),
            "letramento": corr(p.dependencia, p.letramento),
            "julgamento_x_verificacao": corr(p.julgamento, p.verificacao),
            "julgamento_x_letramento": corr(p.julgamento, p.letramento),
        },
        "distribuicoes": {
            "dependencia_1a6": distribuicao(p.dependencia, 1, 6),
            "julgamento_1a5": distribuicao(p.julgamento, 1, 5),
        },
        "alfa_cronbach": {"dependencia_20itens": alfa(dep_itens), "julgamento_6itens": alfa(jul_itens)},
        "dentro_de_estratos": {},
        "por_area_Q05": {},
    }
    for nome, mascara in [
            ("uso_abaixo_mediana", p.uso <= p.uso.median()),
            ("uso_acima_mediana", p.uso > p.uso.median()),
            ("letramento_tercil_baixo", p.letramento <= p.letramento.quantile(1 / 3)),
            ("letramento_tercil_alto", p.letramento > p.letramento.quantile(2 / 3))]:
        saida["dentro_de_estratos"][nome] = corr(p.loc[mascara, "dependencia"], p.loc[mascara, "julgamento"])
    for area, sub in p.groupby(df["Q05"]):
        if len(sub) >= 40:
            saida["por_area_Q05"][str(area)[:30]] = corr(sub.dependencia, sub.julgamento)
    return saida


# --------------------------------------------------------------------- Shi
def shi():
    df = pd.read_csv(DADOS / "shi_2026" / "analysis_wide.tab", sep="\t")
    pessoa = pd.DataFrame({
        "O": df[[f"O_{w}" for w in range(1, 7)]].mean(axis=1),
        "P": df[[f"P_{w}" for w in range(1, 7)]].mean(axis=1),
        "C": df[[f"C_{w}" for w in range(1, 7)]].mean(axis=1),
        "B": df[[f"B_{w}" for w in range(1, 7)]].mean(axis=1),
        "gpa_z": df["gpa_z"], "letramento_z": df["ai_literacy_z"],
        "stem": df["stem"], "ano": df["year"], "idade": df["age"], "male": df["male"],
        "U2": df["U2"], "U3": df["U3"], "n_ondas": df["n_waves"],
        "ficou_onda6": df["O_6"].notna().astype(float),
        "sempre_usuario": (df[[f"nonuser_{w}" for w in range(1, 7)]].max(axis=1) == 0).astype(float),
    })
    # Painel longo para dentro da pessoa e defasagens.
    linhas = []
    for w in range(1, 7):
        linhas.append(pd.DataFrame({
            "id": df["id"], "onda": w, "O": df[f"O_{w}"], "P": df[f"P_{w}"],
            "C": df[f"C_{w}"], "B": df[f"B_{w}"]}))
    longo = pd.concat(linhas).dropna(subset=["O", "P"])
    for c in ["O", "P", "C", "B"]:
        longo[c + "_centrado"] = longo[c] - longo.groupby("id")[c].transform("mean")
    longo = longo.sort_values(["id", "onda"])
    longo["O_ant"] = longo.groupby("id")["O"].shift(1)
    longo["P_ant"] = longo.groupby("id")["P"].shift(1)
    longo["onda_ant"] = longo.groupby("id")["onda"].shift(1)
    defas = longo[longo["onda"] - longo["onda_ant"] == 1].copy()
    for w in range(2, 7):
        defas[f"onda{w}"] = (defas["onda"] == w).astype(float)
    dummies_onda = [f"onda{w}" for w in range(3, 7)]  # onda 2 e a referencia

    mud = pd.DataFrame({"dO": df["O_6"] - df["O_1"], "dP": df["P_6"] - df["P_1"],
                        "O1": df["O_1"], "P1": df["P_1"]})
    ficou = pessoa["ficou_onda6"] == 1
    saida = {
        "n": int(len(df)),
        "entre_pessoas": {
            "O_x_P_reproducao": corr(pessoa.O, pessoa.P),
            "O_x_C": corr(pessoa.O, pessoa.C),
            "O_x_B_vies": corr(pessoa.O, pessoa.B),
            "gpa_x_P": corr(pessoa.gpa_z, pessoa.P),
            "gpa_x_O": corr(pessoa.gpa_z, pessoa.O),
            "letramento_x_O": corr(pessoa.letramento_z, pessoa.O),
            "letramento_x_P": corr(pessoa.letramento_z, pessoa.P),
            "parcial_O_P_controlando_gpa": parcial(pessoa.O, pessoa.P, pessoa[["gpa_z"]]),
            "parcial_O_P_controlando_letramento": parcial(pessoa.O, pessoa.P, pessoa[["letramento_z"]]),
            "parcial_O_P_controlando_gpa_e_letramento": parcial(
                pessoa.O, pessoa.P, pessoa[["gpa_z", "letramento_z"]]),
            "ols_P_sobre_O_e_controles": ols(pessoa.P, pessoa[
                ["O", "gpa_z", "letramento_z", "stem", "ano", "idade", "male", "U2", "U3"]]),
            "onda1_apenas_O1_x_P1": corr(df["O_1"], df["P_1"]),
            "onda6_apenas_O6_x_P6": corr(df["O_6"], df["P_6"]),
            "so_quem_sempre_usou": corr(pessoa.loc[pessoa.sempre_usuario == 1, "O"],
                                        pessoa.loc[pessoa.sempre_usuario == 1, "P"]),
            "so_completistas_6_ondas": corr(pessoa.loc[pessoa.n_ondas == 6, "O"],
                                            pessoa.loc[pessoa.n_ondas == 6, "P"]),
        },
        "atrito_quem_ficou_menos_quem_saiu_na_base": {
            "O1": welch(df.loc[ficou, "O_1"], df.loc[~ficou, "O_1"]),
            "P1": welch(df.loc[ficou, "P_1"], df.loc[~ficou, "P_1"]),
            "C1": welch(df.loc[ficou, "C_1"], df.loc[~ficou, "C_1"]),
            "gpa_z": welch(df.loc[ficou, "gpa_z"], df.loc[~ficou, "gpa_z"]),
            "letramento_z": welch(df.loc[ficou, "ai_literacy_z"], df.loc[~ficou, "ai_literacy_z"]),
            "dias_ia_1": welch(df.loc[ficou, "ai_days_1"], df.loc[~ficou, "ai_days_1"]),
            "pct_ficou": r3(100 * ficou.mean()),
        },
        "dentro_da_pessoa": {
            "centrado_todas_ondas_O_x_P": corr(longo.O_centrado, longo.P_centrado),
            "centrado_O_x_C": corr(longo.O_centrado, longo.C_centrado),
            "centrado_O_x_B": corr(longo.O_centrado, longo.B_centrado),
            "n_obs_painel": int(len(longo)),
            "defasado_P_sobre_O_ant_e_P_ant": ols(defas.P, defas[["O_ant", "P_ant"] + dummies_onda]),
            "defasado_reverso_O_sobre_P_ant_e_O_ant": ols(defas.O, defas[["P_ant", "O_ant"] + dummies_onda]),
            "mudanca_O1_para_O6_x_P1_para_P6": corr(mud.dO, mud.dP),
            "mudanca_parcial_controlando_base": parcial(mud.dO, mud.dP, mud[["O1", "P1"]]),
            "regressao_a_media_O1_x_dO": corr(mud.O1, mud.dO),
            "regressao_a_media_P1_x_dP": corr(mud.P1, mud.dP),
            "base_P1_x_mudanca_O": corr(mud.P1, mud.dO),
            "base_O1_x_mudanca_P": corr(mud.O1, mud.dP),
        },
        "artefato_aritmetico_do_vies": {
            "nota": "B e C menos P por construcao; se O anda com P menor e C igual, O x B positivo sai da aritmetica",
            "parcial_O_B_controlando_P": parcial(pessoa.O, pessoa.B, pessoa[["P"]]),
            "parcial_O_C_controlando_P": parcial(pessoa.O, pessoa.C, pessoa[["P"]]),
        },
    }
    return saida


# ------------------------------------------------------------------- HAIID
def haiid():
    df = pd.read_csv(DADOS / "haiid" / "repo" / "haiid_dataset.csv", low_memory=False)
    df["conselho_correto"] = (df["advice"] > 0).astype(float)
    df["inicial_correta"] = (df["response_1"] > 0).astype(float)
    df["discordancia"] = np.sign(df["response_1"]) != np.sign(df["advice"])
    df["adotou"] = (np.sign(df["response_2"]) == np.sign(df["advice"])).astype(float)
    df["conf_inicial"] = df["response_1"].abs()
    df["forca_conselho"] = df["advice"].abs()
    disc = df[df["discordancia"]].copy()

    def por_participante(sub, coluna="adotou"):
        g = sub.groupby(["participant_id", "advice_source", "task_name"])[coluna].mean().reset_index()
        return g

    def diferenca_participante(sub, coluna="adotou"):
        g = por_participante(sub, coluna)
        return welch(g.loc[g.advice_source == "ai", coluna], g.loc[g.advice_source == "human", coluna])

    saida = {
        "n_interacoes": int(len(df)), "n_participantes": int(df.participant_id.nunique()),
        "adocao_discordancia_nivel_interacao": {
            f: {"pct": r3(100 * disc.loc[disc.advice_source == f, "adotou"].mean()),
                "n_interacoes": int((disc.advice_source == f).sum())} for f in ["ai", "human"]},
        "adocao_discordancia_nivel_participante": diferenca_participante(disc),
        "conselho_errado_nivel_participante": diferenca_participante(disc[disc.conselho_correto == 0]),
        "conselho_correto_nivel_participante": diferenca_participante(disc[disc.conselho_correto == 1]),
        "por_tarefa_nivel_participante": {
            t: diferenca_participante(disc[disc.task_name == t]) for t in sorted(disc.task_name.unique())},
        "sem_art_nivel_participante": diferenca_participante(disc[disc.task_name != "art"]),
        "sem_dermatology_e_sarcasm": diferenca_participante(
            disc[~disc.task_name.isin(["dermatology", "sarcasm"])]),
        "composicao_participantes_por_tarefa_e_fonte": {
            t: {f: int(df[(df.task_name == t) & (df.advice_source == f)].participant_id.nunique())
                for f in ["ai", "human"]} for t in sorted(df.task_name.unique())},
        "equilibrio_base_nivel_participante_ai_menos_humano": {
            c: diferenca_participante(df, c) for c in
            ["inicial_correta", "conf_inicial", "conselho_correto", "forca_conselho", "perceived_accuracy"]},
        "equilibrio_por_tarefa_conselho_correto": {
            t: diferenca_participante(df[df.task_name == t], "conselho_correto")
            for t in sorted(df.task_name.unique())},
        "adocao_por_confianca_inicial_interacao": {},
    }
    disc["faixa_conf"] = pd.cut(disc.conf_inicial, [0, 0.34, 0.67, 1.01],
                                labels=["baixa", "media", "alta"])
    for faixa, sub in disc.groupby("faixa_conf", observed=True):
        saida["adocao_por_confianca_inicial_interacao"][str(faixa)] = {
            f: {"pct_adocao": r3(100 * sub.loc[sub.advice_source == f, "adotou"].mean()),
                "n_interacoes": int((sub.advice_source == f).sum()),
                "n_participantes": int(sub.loc[sub.advice_source == f, "participant_id"].nunique())}
            for f in ["ai", "human"]}
    # Erro ingenuo (interacoes como independentes) contra erro por participante.
    a = disc.loc[disc.advice_source == "ai", "adotou"]; b = disc.loc[disc.advice_source == "human", "adotou"]
    se_ingenuo = np.sqrt(a.var(ddof=1) / len(a) + b.var(ddof=1) / len(b))
    g = por_participante(disc)
    ga = g.loc[g.advice_source == "ai", "adotou"]; gb = g.loc[g.advice_source == "human", "adotou"]
    se_part = np.sqrt(ga.var(ddof=1) / len(ga) + gb.var(ddof=1) / len(gb))
    saida["agrupamento"] = {
        "se_diferenca_ingenuo_interacoes": r3(se_ingenuo),
        "se_diferenca_por_participante": r3(se_part),
        "razao_se_participante_sobre_ingenuo": r3(se_part / se_ingenuo),
        "interacoes_discordantes_por_participante_media": r3(len(disc) / disc.participant_id.nunique()),
    }
    return saida


# -------------------------------------------------------------------- Song
def song():
    df = pd.read_excel(DADOS / "song_2026" / "AI_chatbot_student_wellbeing_deidentified.xlsx")

    def col(item):
        return pd.to_numeric(df.iloc[:, item + 6 if item <= 25 else item + 20], errors="coerce")

    def media(itens, inverter=(), teto=None):
        partes = []
        for it in itens:
            s = col(it)
            if it in inverter:
                s = (teto + 1) - s
            partes.append(s)
        return pd.concat(partes, axis=1).mean(axis=1)

    p = pd.DataFrame({
        "uso": media(range(5, 14)),
        # Itens 5,6,8,9: frequencia e duracao. Itens 7,10,11,12,13: vinculo e preferencia.
        "uso_frequencia": media([5, 6, 8, 9]),
        "uso_vinculo": media([7, 10, 11, 12, 13]),
        "suporte": media(range(14, 26)),
        "suporte_familia": media(range(14, 18)),
        "suporte_amigos": media(range(18, 22)),
        "suporte_outros": media(range(22, 26)),
        "solidao": media(range(28, 36), inverter=(30, 32, 34, 35), teto=4),
        "solidao_sem_itens_ia": media([28, 29, 30, 31, 32, 33], inverter=(30, 32), teto=4),
        "autoeficacia": media(range(36, 46)),
        "bem_estar": media(range(46, 55), inverter=(46, 48, 49, 50), teto=6),
        "serie": col(3), "sexo": col(1), "solteiro": col(2),
    })
    indices = ["uso", "suporte", "solidao_sem_itens_ia", "autoeficacia", "bem_estar"]
    matriz = p[indices].corr()
    # Primeiro componente principal dos indices de autorrelato (metodo comum).
    autoval = np.linalg.eigvalsh(matriz.values)[::-1]
    saida = {
        "n": int(len(df)),
        "reproducao_com_uso": {c: corr(p.uso, p[c]) for c in indices[1:] + ["solidao"]},
        "parciais": {
            "uso_x_autoeficacia_controlando_suporte": parcial(p.uso, p.autoeficacia, p[["suporte"]]),
            "uso_x_autoeficacia_controlando_suporte_e_bem_estar": parcial(
                p.uso, p.autoeficacia, p[["suporte", "bem_estar"]]),
            "uso_x_bem_estar_controlando_suporte_e_autoeficacia": parcial(
                p.uso, p.bem_estar, p[["suporte", "autoeficacia"]]),
            "uso_x_suporte_controlando_autoeficacia": parcial(p.uso, p.suporte, p[["autoeficacia"]]),
            "uso_x_solidao_sem_ia_controlando_suporte": parcial(
                p.uso, p.solidao_sem_itens_ia, p[["suporte"]]),
            "suporte_x_autoeficacia_controlando_uso": parcial(p.suporte, p.autoeficacia, p[["uso"]]),
        },
        "composicao_do_indice_de_uso": {
            "frequencia_x_autoeficacia": corr(p.uso_frequencia, p.autoeficacia),
            "vinculo_x_autoeficacia": corr(p.uso_vinculo, p.autoeficacia),
            "frequencia_x_suporte": corr(p.uso_frequencia, p.suporte),
            "vinculo_x_suporte": corr(p.uso_vinculo, p.suporte),
            "frequencia_x_solidao_sem_ia": corr(p.uso_frequencia, p.solidao_sem_itens_ia),
            "vinculo_x_solidao_sem_ia": corr(p.uso_vinculo, p.solidao_sem_itens_ia),
            "frequencia_x_vinculo": corr(p.uso_frequencia, p.uso_vinculo),
        },
        "uso_x_subescalas_suporte": {c: corr(p.uso, p[c]) for c in
                                     ["suporte_familia", "suporte_amigos", "suporte_outros"]},
        "controles_negativos_demografia": {c: corr(p.uso, p[c]) for c in ["serie", "sexo", "solteiro"]},
        "matriz_entre_indices": {a: {b: r3(matriz.loc[a, b]) for b in indices} for a in indices},
        "primeiro_componente_pct_variancia": r3(100 * autoval[0] / autoval.sum()),
        "distribuicoes": {
            "uso_1a5": distribuicao(p.uso, 1, 5),
            "autoeficacia_1a4": distribuicao(p.autoeficacia, 1, 4),
            "suporte_1a7": distribuicao(p.suporte, 1, 7),
            "solidao_sem_ia_1a4": distribuicao(p.solidao_sem_itens_ia, 1, 4),
        },
        "dentro_de_estratos_suporte": {
            "suporte_abaixo_mediana_uso_x_autoeficacia": corr(
                p.loc[p.suporte <= p.suporte.median(), "uso"],
                p.loc[p.suporte <= p.suporte.median(), "autoeficacia"]),
            "suporte_acima_mediana_uso_x_autoeficacia": corr(
                p.loc[p.suporte > p.suporte.median(), "uso"],
                p.loc[p.suporte > p.suporte.median(), "autoeficacia"]),
        },
    }
    return saida


# ------------------------------------------------------------------ Losada
def losada():
    df = pd.read_csv(DADOS / "losada_2026" / "datos.csv")
    dep, cre, efi = df["W_DIA"], df["X_CRE"], df["M_EFI"]
    itens_dep = df[[f"DIA{i}" for i in range(1, 7)]]
    # Media geral dos outros blocos, sem dependencia nem o desfecho: proxy grosseiro
    # de estilo de resposta na mesma escala de frequencia.
    outros = df[[c for c in df.columns if c.startswith(("CRE_", "EF", "PS"))]]
    estilo = outros.mean(axis=1)
    topo = dep >= dep.quantile(0.75)
    saida = {
        "n": int(len(df)),
        "reproducao": {
            "dependencia_x_criatividade": corr(dep, cre),
            "dependencia_x_autoeficacia": corr(dep, efi),
            "dependencia_x_frequencia_uso": corr(dep, df["C3_UDC"]),
        },
        "spearman": {
            "criatividade": corr(dep, cre, "spearman"),
            "autoeficacia": corr(dep, efi, "spearman"),
        },
        "distribuicoes": {
            "dependencia_1a5": distribuicao(dep, 1, 5),
            "criatividade_1a5": distribuicao(cre, 1, 5),
            "autoeficacia_1a5": distribuicao(efi, 1, 5),
            "pct_dependencia_ate_1_5": r3(100 * (dep <= 1.5).mean()),
            "pct_dependencia_ate_2": r3(100 * (dep <= 2).mean()),
            "pct_dependencia_3_ou_mais": r3(100 * (dep >= 3).mean()),
            "pct_dependencia_4_ou_mais": r3(100 * (dep >= 4).mean()),
        },
        "itens_dependencia": {
            c: {"media": r3(df[c].mean()), "pct_resposta_1": r3(100 * (df[c] == 1).mean()),
                "x_criatividade": corr(df[c], cre), "x_autoeficacia": corr(df[c], efi)}
            for c in itens_dep.columns},
        "alfa_cronbach": {
            "dependencia": alfa(itens_dep),
            "autoeficacia_EF1_EF6": alfa(df[[f"EF{i}" for i in range(1, 7)]]),
            "criatividade_itens_do_indice": alfa(df[["CRE_PER1", "CRE_PER2", "CRE_EFI2", "CRE_EFI3",
                                                     "CRE_PER3", "CRE_EFI5", "CRE_EFI6", "CRE_PER4"]]),
        },
        "restricao_de_amplitude": {
            "so_dependencia_2_ou_mais_criatividade": corr(dep[dep >= 2], cre[dep >= 2]),
            "so_dependencia_2_ou_mais_autoeficacia": corr(dep[dep >= 2], efi[dep >= 2]),
            "quartil_superior_menos_resto_criatividade": welch(cre[topo], cre[~topo]),
            "quartil_superior_menos_resto_autoeficacia": welch(efi[topo], efi[~topo]),
            "medias_por_quintil_dependencia": {},
        },
        "parciais": {
            "dep_x_criatividade_controlando_frequencia": parcial(dep, cre, df[["C3_UDC"]]),
            "dep_x_autoeficacia_controlando_frequencia": parcial(dep, efi, df[["C3_UDC"]]),
            "dep_x_criatividade_controlando_estilo_resposta": parcial(dep, cre, estilo.to_frame("estilo")),
            "dep_x_autoeficacia_controlando_estilo_resposta": parcial(dep, efi, estilo.to_frame("estilo")),
            "frequencia_x_criatividade": corr(df["C3_UDC"], cre),
            "frequencia_x_autoeficacia": corr(df["C3_UDC"], efi),
        },
    }
    df["_quintil"] = pd.qcut(dep.rank(method="first"), 5, labels=["Q1", "Q2", "Q3", "Q4", "Q5"])
    for nome, sub in df.groupby("_quintil", observed=True):
        saida["restricao_de_amplitude"]["medias_por_quintil_dependencia"][str(nome)] = {
            "dependencia_media": r3(sub.W_DIA.mean()), "criatividade": r3(sub.X_CRE.mean()),
            "autoeficacia": r3(sub.M_EFI.mean()), "n": int(len(sub))}
    # Correlacao desatenuada por confiabilidade.
    a_dep = alfa(itens_dep)
    saida["desatenuada"] = {
        "criatividade": r3(corr(dep, cre)["r"] / np.sqrt(a_dep * saida["alfa_cronbach"]["criatividade_itens_do_indice"])),
        "autoeficacia": r3(corr(dep, efi)["r"] / np.sqrt(a_dep * saida["alfa_cronbach"]["autoeficacia_EF1_EF6"])),
    }
    return saida


# -------------------------------------------------------------------- PISA
def pisa():
    """So derivados do pacote. Sem microdados, o teste e entre especificacoes."""
    zpath = DADOS / "pisa_2025" / "PISA2025_AI_purpose_LDW_replication_code_v1.1.zip"
    with zipfile.ZipFile(zpath) as zf:
        def ler(sufixo):
            nome = next(n for n in zf.namelist() if n.endswith(sufixo))
            return pd.read_csv(io.BytesIO(zf.read(nome)), low_memory=False)
        stress = ler("results/R2_stress.csv")
        principal = ler("results/R1_main.csv")
        sistemas = ler("results/R3_system_estimates.csv")
        oster = ler("results/R2_oster.csv")
    finalidades = ["AI_LEARN", "AI_RESEARCH", "AI_SUMMARIZE", "AI_DRAFT"]

    def coefs(teste, modelo):
        sub = stress[(stress.test == teste) & (stress.model == modelo) & (stress.term.isin(finalidades))]
        return {r.term: {"b": round(float(r.b), 4), "se": round(float(r.se), 4), "p": float(r.p), "n": int(r.n)}
                for r in sub.itertuples()}

    saida = {"nota": "coeficientes lidos dos derivados CC BY 4.0 do pacote, nao recalculados de microdados",
             "por_especificacao": {}, "atenuacao_pct_contra_baseline": {},
             "sistemas_sinal": {}, "oster_delta": {}}
    testes = ["0 baseline (cluster SE)", "9 one purpose at a time", "8a no student controls",
              "5b IPW for AI-item response", "7 sample A, missing indicators",
              "12 extended: + prior knowledge CPPK (10 PVs, BRR, Rubin)"]
    for modelo in ["SHOW_PP", "DISENG_PP", "LEARN_TIME"]:
        saida["por_especificacao"][modelo] = {t: coefs(t, modelo) for t in testes}
        base = saida["por_especificacao"][modelo]["0 baseline (cluster SE)"]
        for t in testes[1:]:
            atual = saida["por_especificacao"][modelo][t]
            saida["atenuacao_pct_contra_baseline"].setdefault(modelo, {})[t] = {
                f: (r3(100 * (1 - atual[f]["b"] / base[f]["b"])) if f in atual and base[f]["b"] else None)
                for f in finalidades}
    for modelo in ["SHOW_PP", "DISENG_PP", "LEARN_TIME"]:
        saida["sistemas_sinal"][modelo] = {}
        for f in finalidades:
            sub = sistemas[(sistemas.model == modelo) & (sistemas.term == f)]
            pooled = saida["por_especificacao"][modelo]["0 baseline (cluster SE)"][f]["b"]
            saida["sistemas_sinal"][modelo][f] = {
                "n_sistemas": int(len(sub)), "mediana_b": r3(sub.b.median()),
                "q1_b": r3(sub.b.quantile(0.25)), "q3_b": r3(sub.b.quantile(0.75)),
                "pct_sistemas_mesmo_sinal_do_pooled": r3(100 * (np.sign(sub.b) == np.sign(pooled)).mean())}
    for r in oster.itertuples():
        saida["oster_delta"].setdefault(r.model, {})[r.term] = {
            "delta": r3(r.delta), "b": r3(r.b), "b_curto": r3(r.b_short)}
    prim = principal[(principal.family == "primary") & (principal.term.isin(finalidades))]
    saida["efeito_em_dp_do_desfecho"] = {
        r.outcome: {} for r in prim.itertuples()}
    for r in prim.itertuples():
        saida["efeito_em_dp_do_desfecho"][r.outcome][r.term] = r3(r.b_sd)
    return saida


def main():
    resultados = {
        "gerado_em": "2026-12-20",
        "papel": "critico e refutador, descobertas 1",
        "liu_2026": liu(),
        "shi_2026": shi(),
        "haiid_2022": haiid(),
        "song_2026": song(),
        "losada_2026": losada(),
        "pisa_2025_derivados": pisa(),
    }
    destino = AQUI / "resultados-descobertas1-critico.json"
    destino.write_text(json.dumps(resultados, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(resultados, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
