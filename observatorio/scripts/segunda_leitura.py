#!/usr/bin/env python3
"""Segunda leitura do observatório: HAIID, Song, Losada e derivados PISA.

Uso:
    python3 segunda_leitura.py [--dados DIR] [--saida resultados-segunda-leitura.json]

Baixa para DIR, fora do repositório público:
  - HAIID (GitHub kailas-v/human-ai-interactions, MIT), só o CSV principal
  - Song 2026 (figshare DOI 10.6084/m9.figshare.34829139.v1; licença não
    declarada na API do figshare na checagem de 20/12/2026, só agregado aqui)
  - Losada et al. 2026 (Zenodo 24830828, CC BY 4.0)
  - PISA 2025 pacote de replicação (Zenodo 23690572; o zip NÃO contém
    microdados de estudantes, só código e resultados derivados CC BY 4.0;
    microdados OECD exigem formulário próprio e não são baixados aqui)

Imprime e grava só resultados agregados. Requer pandas, numpy, openpyxl, scipy.
"""
import argparse
import io
import json
import urllib.request
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

UA = {"User-Agent": "human-ai-coevolution-lab-observatory/1.0"}


def baixar(url, destino):
    if destino.exists() and destino.stat().st_size > 0:
        return destino
    destino.parent.mkdir(parents=True, exist_ok=True)
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=300) as r:
        destino.write_bytes(r.read())
    return destino


def baixar_json(url):
    req = urllib.request.Request(url, headers=UA)
    return json.loads(urllib.request.urlopen(req, timeout=120).read())


def corr_series(a, b):
    d = pd.concat([a, b], axis=1).dropna()
    r, p = stats.pearsonr(d.iloc[:, 0], d.iloc[:, 1])
    return {"r": round(float(r), 3), "p": float(p), "n": int(len(d))}


# ------------------------------------------------------------------- HAIID
def analisar_haiid(dados):
    caminho = baixar(
        "https://raw.githubusercontent.com/kailas-v/human-ai-interactions/master/haiid_dataset.csv",
        dados / "haiid" / "haiid_dataset.csv",
    ) if not (dados / "haiid" / "repo" / "haiid_dataset.csv").exists() else dados / "haiid" / "repo" / "haiid_dataset.csv"
    df = pd.read_csv(caminho)
    # advice/response em [-1,1]: sinal positivo = rótulo correto, módulo = confiança.
    df["conselho_correto"] = df["advice"] > 0
    df["inicial_correta"] = df["response_1"] > 0
    df["final_correta"] = df["response_2"] > 0
    df["discordancia"] = np.sign(df["response_1"]) != np.sign(df["advice"])
    df["adotou"] = np.sign(df["response_2"]) == np.sign(df["advice"])
    df["trocou"] = (df["response_1"] * df["response_2"]) < 0

    def recorte(sub):
        disc = sub[sub["discordancia"]]
        return {
            "n_interacoes": int(len(sub)),
            "n_participantes": int(sub["participant_id"].nunique()),
            "acuracia_do_conselho_pct": round(100 * sub["conselho_correto"].mean(), 2),
            "acuracia_inicial_pct": round(100 * sub["inicial_correta"].mean(), 2),
            "acuracia_final_pct": round(100 * sub["final_correta"].mean(), 2),
            "taxa_troca_resposta_pct": round(100 * sub["trocou"].mean(), 2),
            "confianca_inicial_media": round(float(df_conf(sub, "response_1")), 3),
            "confianca_final_media": round(float(df_conf(sub, "response_2")), 3),
            "discordancia_n": int(len(disc)),
            "adocao_em_discordancia_pct": round(100 * disc["adotou"].mean(), 2) if len(disc) else None,
        }

    def df_conf(sub, col):
        return sub[col].abs().mean()

    saida = {
        "fonte": "Vodrahalli et al. (2022), HAIID, GitHub kailas-v/human-ai-interactions, MIT",
        "n_interacoes": int(len(df)),
        "n_participantes": int(df["participant_id"].nunique()),
        "por_fonte_percebida": {f: recorte(df[df["advice_source"] == f]) for f in ["ai", "human"]},
        "discordancia_por_fonte_e_correcao_do_conselho": {},
        "adocao_em_discordancia_por_tarefa_e_fonte": {},
        "art_por_acuracia_declarada": {},
        "survey_por_participante": {},
        "limite": "Sem coluna de fonte real separada da percebida; cada participante viu uma fonte e uma tarefa; interações agrupadas por participante, só descritivas.",
    }
    for fonte in ["ai", "human"]:
        for correto in [True, False]:
            sub = df[(df["advice_source"] == fonte) & df["discordancia"] & (df["conselho_correto"] == correto)]
            chave = f"{fonte}_conselho_{'correto' if correto else 'errado'}"
            saida["discordancia_por_fonte_e_correcao_do_conselho"][chave] = {
                "n": int(len(sub)),
                "adocao_pct": round(100 * sub["adotou"].mean(), 2),
                "variacao_media_confianca": round(float((sub["response_2"].abs() - sub["response_1"].abs()).mean()), 3),
            }
    for tarefa, sub_t in df.groupby("task_name"):
        saida["adocao_em_discordancia_por_tarefa_e_fonte"][tarefa] = {}
        for fonte in ["ai", "human"]:
            sub = sub_t[(sub_t["advice_source"] == fonte) & sub_t["discordancia"]]
            saida["adocao_em_discordancia_por_tarefa_e_fonte"][tarefa][fonte] = {
                "n": int(len(sub)),
                "adocao_pct": round(100 * sub["adotou"].mean(), 2) if len(sub) else None,
            }
    art = df[df["task_name"] == "art"]
    for acc, sub_a in art.groupby("perceived_accuracy"):
        saida["art_por_acuracia_declarada"][str(int(acc))] = {}
        for fonte in ["ai", "human"]:
            sub = sub_a[(sub_a["advice_source"] == fonte) & sub_a["discordancia"]]
            saida["art_por_acuracia_declarada"][str(int(acc))][fonte] = {
                "n": int(len(sub)),
                "adocao_pct": round(100 * sub["adotou"].mean(), 2) if len(sub) else None,
            }
    pessoas = df.drop_duplicates("participant_id")
    for fonte in ["ai", "human"]:
        sub = pessoas[pessoas["advice_source"] == fonte]
        saida["survey_por_participante"][fonte] = {
            "n_participantes": int(len(sub)),
            **{c: round(float(pd.to_numeric(sub[c], errors="coerce").mean()), 3)
               for c in ["survey_q1_perceived_advice_accuracy", "survey_q2_helpfulness_of_advice",
                         "survey_q3_trust_in_advice", "survey_q4_prefers_human_or_AI",
                         "survey_q5_AI_in_life"]},
        }
    return saida


# -------------------------------------------------------------------- Song
def analisar_song(dados):
    destino = dados / "song_2026" / "AI_chatbot_student_wellbeing_deidentified.xlsx"
    if not destino.exists():
        meta = baixar_json("https://api.figshare.com/v2/articles/34829139")
        url = meta["files"][0]["download_url"]
        baixar(url, destino)
    df = pd.read_excel(destino)
    # Itens numerados 1 a 54; multiescolhas 4, 26 e 27 expandidas em colunas.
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
    idx = pd.DataFrame({
        "uso_chatbot": media(range(5, 14)),
        "suporte_social": media(range(14, 26)),
        "solidao": media(range(28, 36), inverter=(30, 32, 34, 35), teto=4),
        "solidao_sem_itens_ia": media([28, 29, 30, 31, 32, 33], inverter=(30, 32), teto=4),
        "autoeficacia": media(range(36, 46)),
        "bem_estar_9itens": media(range(46, 55), inverter=(46, 48, 49, 50), teto=6),
        "bem_estar_7itens": media(range(46, 53), inverter=(46, 48, 49, 50), teto=6),
    })
    return {
        "fonte": "Song, Jianning (2026). figshare DOI 10.6084/m9.figshare.34829139.v1. Licença não declarada na API do figshare em 20/12/2026; só agregado com atribuição.",
        "n_participantes": int(len(df)),
        "medias": {c: round(float(idx[c].mean()), 3) for c in idx.columns},
        "correlacoes_com_uso": {c: corr_series(idx["uso_chatbot"], idx[c]) for c in idx.columns if c != "uso_chatbot"},
        "ia_como_fonte_de_apoio_pct": {
            "ajuda_pratica_item26": round(float(df.iloc[:, 38].mean() * 100), 1),
            "conforto_item27": round(float(df.iloc[:, 46].mean() * 100), 1),
        },
        "limite": "Transversal, autorrelato, estudantes universitários chineses, sem codebook de rótulos no arquivo; direção das escalas reconstruída da redação dos itens e conferida pelos sinais.",
    }


# ------------------------------------------------------------------ Losada
def analisar_losada(dados):
    destino = dados / "losada_2026" / "datos.csv"
    if not destino.exists():
        meta = baixar_json("https://zenodo.org/api/records/24830828")
        arquivo = next(f for f in meta["files"] if f["key"] == "datos.csv")
        baixar(arquivo["links"]["self"], destino)
    df = pd.read_csv(destino)
    rotulos = {"W_DIA": "dependencia", "X_CRE": "criatividade", "M_EFI": "autoeficacia",
               "Y_PS": "resolucao_problemas", "C3_UDC": "frequencia_uso", "C2_RA": "rendimento"}
    return {
        "fonte": "Losada Iglesias et al. (2026). Zenodo DOI 10.5281/zenodo.24830828, CC BY 4.0",
        "n_participantes": int(len(df)),
        "medias": {rotulos[c]: round(float(df[c].mean()), 3) for c in rotulos},
        "correlacoes_da_dependencia": {
            rotulos[c]: corr_series(df["W_DIA"], df[c]) for c in rotulos if c != "W_DIA"
        },
        "limite": "Leitura bivariada simples; não testa o modelo de mediação e moderação do estudo original.",
    }


# -------------------------------------------------------------------- PISA
def analisar_pisa_derivados(dados):
    destino = dados / "pisa_2025" / "PISA2025_AI_purpose_LDW_replication_code_v1.1.zip"
    if not destino.exists():
        meta = baixar_json("https://zenodo.org/api/records/23690572")
        baixar(meta["files"][0]["links"]["self"], destino)
    with zipfile.ZipFile(destino) as z:
        nomes = [i.filename for i in z.infolist() if not i.is_dir()]
        raiz = nomes[0].split("/")[0]
        def ler_csv(sufixo):
            nome = next(n for n in nomes if n.endswith(sufixo))
            return pd.read_csv(io.BytesIO(z.read(nome)))
        tabela1 = ler_csv("results/R4_table1.csv")
        principal = ler_csv("results/R1_main.csv")
        sistemas = ler_csv("results/R8_S3_systems.csv")
    finalidades = {"AI_SUMMARIZE": "resumir", "AI_RESEARCH": "pesquisar",
                   "AI_DRAFT": "redigir", "AI_LEARN": "aprender"}
    shares = {r.variable: {"pct_ponderado": round(100 * r.mean, 2), "n": int(r.n)}
              for r in tabela1.iloc[:5].itertuples()}
    coefs = []
    for r in principal[(principal.family == "primary") & (principal.term.isin(finalidades))].itertuples():
        coefs.append({"desfecho": r.outcome, "finalidade": finalidades[r.term],
                      "b": round(float(r.b), 4), "b_em_dp_do_desfecho": round(float(r.b_sd), 4),
                      "q_bh": float(r.q), "n_observacoes": int(r.n), "escolas": int(r.schools)})
    brasil = sistemas[sistemas.CNT == "BRA"].iloc[0]
    return {
        "fonte": "Lounkaew (2026), pacote de replicação Zenodo DOI 10.5281/zenodo.23690572. Zip sem microdados: código MIT, derivados CC BY 4.0. Microdados OECD exigem formulário e termos próprios, não baixados.",
        "arquivos_no_zip": len(nomes),
        "arquivos_de_microdados_no_zip": [n for n in nomes if n.lower().endswith((".parquet", ".sav", ".dta", ".rds", ".feather"))],
        "uso_ao_menos_mensal_pct_ponderado_amostra_b": shares,
        "coeficientes_primarios_do_pacote": coefs,
        "brasil_derivados": {k: (float(v) if isinstance(v, (int, float, np.floating)) else str(v))
                             for k, v in brasil.items()},
        "limite": "Números lidos dos resultados derivados do pacote, não recalculados de microdados; associação com controles e efeitos fixos de escola, não causalidade demonstrada.",
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dados", default=str(Path(__file__).resolve().parent.parent / "dados-locais"))
    ap.add_argument("--saida", default=str(Path(__file__).resolve().parent.parent / "resultados-segunda-leitura.json"))
    args = ap.parse_args()
    dados = Path(args.dados)
    resultados = {
        "gerado_em": "2026-12-20",
        "haiid": analisar_haiid(dados),
        "song_2026": analisar_song(dados),
        "losada_2026": analisar_losada(dados),
        "pisa_2025_derivados": analisar_pisa_derivados(dados),
    }
    Path(args.saida).write_text(json.dumps(resultados, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(resultados, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
