#!/usr/bin/env python3
"""Observatório do Human-AI Coevolution Lab: baixa bases abertas e roda a primeira leitura.

Uso:
    python3 baixar_e_analisar.py [--dados DIR] [--saida resultados.json]

Baixa para DIR (padrão: observatorio/dados-locais, fora do repositório público):
  - Shi 2026 (Harvard Dataverse, CC0, DOI 10.7910/DVN/QKL3Q6)
  - Liu 2026 (figshare, DOI 10.6084/m9.figshare.35303794)
  - Ada Lovelace Institute 2023 (GitHub, uso livre com crédito aos institutos)

Imprime e grava só resultados agregados. Nenhuma linha individual sai daqui.
Requer: pandas, numpy, openpyxl.
"""
import argparse
import json
import urllib.parse
import urllib.request
from pathlib import Path

import numpy as np
import pandas as pd

UA = {"User-Agent": "human-ai-coevolution-lab-observatory/1.0"}


def baixar(url: str, destino: Path) -> Path:
    if destino.exists() and destino.stat().st_size > 0:
        return destino
    destino.parent.mkdir(parents=True, exist_ok=True)
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=180) as r:
        destino.write_bytes(r.read())
    return destino


def corr(df: pd.DataFrame, a: str, b: str) -> dict:
    sub = df[[a, b]].dropna()
    r = float(sub[a].corr(sub[b])) if len(sub) > 2 else None
    return {"r": round(r, 3) if r is not None else None, "n": int(len(sub))}


# ---------------------------------------------------------------- Shi 2026
def analisar_shi(dados: Path) -> dict:
    # Resolve o arquivo pela API do Dataverse para não depender de id fixo.
    api = "https://dataverse.harvard.edu/api/datasets/:persistentId/?persistentId=doi:10.7910/DVN/QKL3Q6"
    req = urllib.request.Request(api, headers=UA)
    meta = json.loads(urllib.request.urlopen(req, timeout=60).read())
    arquivos = meta["data"]["latestVersion"]["files"]
    alvo = next(f["dataFile"] for f in arquivos if f["dataFile"]["filename"].endswith(".tab"))
    caminho = baixar(
        f"https://dataverse.harvard.edu/api/access/datafile/{alvo['id']}",
        dados / "shi_2026" / alvo["filename"],
    )
    df = pd.read_csv(caminho, sep="\t")
    # O = offloading (1 a 7), P = acurácia sem IA (%), C = confiança (%),
    # B = viés de calibração C menos P, ai_days = dias de uso de IA na semana.
    ondas = []
    for w in range(1, 7):
        ondas.append({
            "onda": w,
            "n_offloading": int(df[f"O_{w}"].notna().sum()),
            "offloading_media": round(float(df[f"O_{w}"].mean()), 3),
            "acuracia_sem_ia_media": round(float(df[f"P_{w}"].mean()), 2),
            "confianca_media": round(float(df[f"C_{w}"].mean()), 2),
            "vies_calibracao_medio": round(float(df[f"B_{w}"].mean()), 2),
            "dias_ia_media": round(float(df[f"ai_days_{w}"].mean()), 3),
        })
    pessoa = pd.DataFrame({
        "O": df[[f"O_{w}" for w in range(1, 7)]].mean(axis=1),
        "P": df[[f"P_{w}" for w in range(1, 7)]].mean(axis=1),
        "C": df[[f"C_{w}" for w in range(1, 7)]].mean(axis=1),
        "B": df[[f"B_{w}" for w in range(1, 7)]].mean(axis=1),
        "dias": df[[f"ai_days_{w}" for w in range(1, 7)]].mean(axis=1),
        "letramento_ia_z": df["ai_literacy_z"],
        "gpa_z": df["gpa_z"],
    })
    mudanca = pd.DataFrame({
        "dO": df["O_6"] - df["O_1"],
        "dP": df["P_6"] - df["P_1"],
        "dB": df["B_6"] - df["B_1"],
        "dC": df["C_6"] - df["C_1"],
    })
    return {
        "fonte": "Shi, Mo (2026). Harvard Dataverse, CC0, DOI 10.7910/DVN/QKL3Q6",
        "n_participantes": int(len(df)),
        "ondas": ondas,
        "entre_pessoas_medias_da_pessoa": {
            "offloading_x_acuracia_sem_ia": corr(pessoa, "O", "P"),
            "offloading_x_confianca": corr(pessoa, "O", "C"),
            "offloading_x_vies_calibracao": corr(pessoa, "O", "B"),
            "dias_ia_x_offloading": corr(pessoa, "dias", "O"),
            "letramento_ia_x_offloading": corr(pessoa, "letramento_ia_z", "O"),
            "letramento_ia_x_acuracia": corr(pessoa, "letramento_ia_z", "P"),
        },
        "dentro_da_pessoa_onda1_para_onda6": {
            "delta_offloading_medio": round(float(mudanca["dO"].mean()), 3),
            "delta_acuracia_medio": round(float(mudanca["dP"].mean()), 2),
            "delta_vies_medio": round(float(mudanca["dB"].mean()), 2),
            "n_com_onda1_e_onda6": int(mudanca["dO"].notna().sum()),
            "delta_offloading_x_delta_acuracia": corr(mudanca, "dO", "dP"),
            "delta_offloading_x_delta_vies": corr(mudanca, "dO", "dB"),
            "delta_offloading_x_delta_confianca": corr(mudanca, "dO", "dC"),
        },
        "limite": "Correlações descritivas, sem os controles do modelo original (RI-CLPM). Atrito entre ondas existe: n cai da onda 1 para a 6.",
    }


# ---------------------------------------------------------------- Liu 2026
FREQ = {"从不": 1, "很少": 2, "偶尔": 3, "有时": 4, "经常": 5, "总是": 6}  # nunca..sempre
CONCORD5 = {"完全不同意": 1, "比较不同意": 2, "不确定": 3, "比较同意": 4, "完全同意": 5}
CONCORD6 = {"完全不同意": 1, "基本不同意": 2, "有点不同意": 3, "有点同意": 4, "基本同意": 5, "完全同意": 6}
DIAS = {"每周1天及以下": 1, "每周2–3天": 2, "每周4–5天": 3, "几乎每天": 4}
HORAS = {"少于30分钟": 1, "30分钟–1小时": 2, "1–2小时": 3, "2–4小时": 4, "4小时以上": 5}


def indice(df, colunas, mapa, inverter=()):
    bloco = df[colunas].replace(mapa).apply(pd.to_numeric, errors="coerce")
    teto = max(mapa.values()) + 1
    for c in inverter:
        bloco[c] = teto - bloco[c]
    return bloco.mean(axis=1)


def analisar_liu(dados: Path) -> dict:
    caminho = baixar(
        "https://ndownloader.figshare.com/files/72509095",
        dados / "liu_2026" / "P2_Deidentified_Survey_Data_801.xlsx",
    )
    df = pd.read_excel(caminho, sheet_name="Data")
    # As colunas da aba Data vêm com o texto da pergunta. A ordem é a do
    # Codebook, então renomeamos por posição para respondent_id, Q01..Q88.
    codebook = pd.read_excel(caminho, sheet_name="Codebook")
    df.columns = list(codebook["variable"])[: len(df.columns)]
    q = lambda *ns: [f"Q{n:02d}" for n in ns]
    pessoa = pd.DataFrame({
        # Uso acadêmico sem os itens de vício/dependência (Q13, Q14 ficam de fora).
        "uso_academico": indice(df, q(10, 11, 12, 15, 16, 17), FREQ),
        "dependencia_conversacional": indice(df, q(*range(49, 69)), CONCORD6),
        "julgamento_independente": indice(df, q(*range(83, 89)), CONCORD5),
        "verificacao_critica": indice(df, q(35, 36, 37, 38, 39), CONCORD5),
        "letramento_ia": indice(df, q(*range(18, 30)), CONCORD5, inverter=q(19, 22, 28)),
        "dias_semana": df["Q07"].replace(DIAS).pipe(pd.to_numeric, errors="coerce"),
        "horas_dia": df["Q08"].replace(HORAS).pipe(pd.to_numeric, errors="coerce"),
    })
    medias = {c: round(float(pessoa[c].mean()), 3) for c in pessoa.columns}
    pares = [
        ("uso_academico", "dependencia_conversacional"),
        ("uso_academico", "julgamento_independente"),
        ("dependencia_conversacional", "julgamento_independente"),
        ("dependencia_conversacional", "verificacao_critica"),
        ("letramento_ia", "dependencia_conversacional"),
        ("letramento_ia", "julgamento_independente"),
        ("dias_semana", "dependencia_conversacional"),
        ("horas_dia", "dependencia_conversacional"),
    ]
    return {
        "fonte": "Liu (2026). figshare, DOI 10.6084/m9.figshare.35303794. Licença não declarada na API do figshare na checagem de 20/12/2026; uso aqui é análise agregada com atribuição, sem redistribuir linhas.",
        "n_participantes": int(len(df)),
        "medias_dos_indices": medias,
        "escalas": "uso 1 a 6, dependência 1 a 6, julgamento e verificação e letramento 1 a 5, dias 1 a 4, horas 1 a 5",
        "correlacoes": {f"{a}_x_{b}": corr(pessoa, a, b) for a, b in pares},
        "limite": "Transversal e autorrelato de uma única universidade. Correlação não mostra direção: dependência pode acompanhar julgamento menor, ou o inverso, ou uma terceira variável.",
    }


# ------------------------------------------------------- Ada Lovelace 2023
def pct_ponderado(df, mascara):
    sub = df[mascara.notna()]
    return round(float(100 * (sub["PV25_Weight"] * mascara[mascara.notna()]).sum() / sub["PV25_Weight"].sum()), 1)


def analisar_ada(dados: Path) -> dict:
    nome = "262400371_Public Attitudes to AI Raw Data NA (1).csv"
    url = "https://raw.githubusercontent.com/AdaLovelaceInstitute/how-do-people-feel-about-ai/main/" + urllib.parse.quote(nome)
    caminho = baixar(url, dados / "ada_lovelace" / nome)
    df = pd.read_csv(caminho, low_memory=False)
    saida = {
        "fonte": "Ada Lovelace Institute e Alan Turing Institute (2023), campo nov-dez/2022. Uso livre com crédito, segundo o README do repositório.",
        "n_linhas_no_csv": int(len(df)),
        "n_reportado_no_readme": 4010,
    }
    for rotulo, sufixo in [("assistentes_virtuais_smart_speakers", "VASS"),
                           ("assistentes_virtuais_saude", "VAH")]:
        aware, exp = df[f"AWARE_{sufixo}"], df[f"EXP_{sufixo}"]
        ben, con = df[f"BENA_{sufixo}"], df[f"CONA_{sufixo}"]
        bloco = {
            "ja_ouviu_falar_pct_ponderado": pct_ponderado(df, (aware == 1).where(aware.isin([1, 2, 3]))),
            "alguma_experiencia_pessoal_pct_ponderado": pct_ponderado(df, exp.isin([1, 2]).where(exp.isin([1, 2, 3]))),
            "ve_beneficio_pct_entre_quem_opinou": pct_ponderado(df, ben.isin([1, 2]).where(ben.isin([1, 2, 3, 4]))),
            "preocupado_pct_entre_quem_opinou": pct_ponderado(df, con.isin([1, 2]).where(con.isin([1, 2, 3, 4]))),
        }
        for grupo, mascara_exp in [("com_experiencia", exp.isin([1, 2])), ("sem_experiencia", exp == 3)]:
            sub = df[mascara_exp]
            bloco[f"ve_beneficio_{grupo}_pct"] = pct_ponderado(sub, sub[f"BENA_{sufixo}"].isin([1, 2]).where(sub[f"BENA_{sufixo}"].isin([1, 2, 3, 4])))
            bloco[f"preocupado_{grupo}_pct"] = pct_ponderado(sub, sub[f"CONA_{sufixo}"].isin([1, 2]).where(sub[f"CONA_{sufixo}"].isin([1, 2, 3, 4])))
            bloco[f"n_{grupo}"] = int(mascara_exp.sum())
        saida[rotulo] = bloco
    saida["limite"] = "Atitude de 2022, antes da popularização dos chatbots generativos. Mede benefício e preocupação percebidos, não aprendizagem nem dependência."
    return saida


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dados", default=str(Path(__file__).resolve().parent.parent / "dados-locais"))
    ap.add_argument("--saida", default=str(Path(__file__).resolve().parent.parent / "resultados.json"))
    args = ap.parse_args()
    dados = Path(args.dados)
    resultados = {
        "gerado_em": "2026-12-20",
        "shi_2026": analisar_shi(dados),
        "liu_2026": analisar_liu(dados),
        "ada_lovelace_2023": analisar_ada(dados),
    }
    Path(args.saida).write_text(json.dumps(resultados, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(resultados, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
