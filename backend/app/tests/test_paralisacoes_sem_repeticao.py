"""As horas de paralisação saem da view sem repetições, nunca da tabela bruta."""
from __future__ import annotations

import re
from pathlib import Path

from app.db.bigquery.queries.module12_capacity import query_paralisacoes_por_berco

APP = Path(__file__).resolve().parents[1]


def test_consulta_le_a_view_vigente_e_as_datas_ja_convertidas():
    sql = query_paralisacoes_por_berco(id_instalacao="Santos", ano=2025)
    tabelas = re.findall(r"(?:FROM|JOIN) `[\w-]+\.\w+\.(\w+)`", sql)
    assert tabelas == ["v_tempos_atracacao_paralisacao_vigente", "v_atracacao_validada"]
    assert "DATETIME_DIFF(p.termino, p.inicio, MINUTE)" in sql
    assert "CAST(a.ano AS INT64) = 2025" in sql and "a.porto_atracacao = 'Santos'" in sql


def test_nenhuma_consulta_do_app_le_a_tabela_bruta():
    bruta = re.compile(r"\{ANTAQ_DATASET\}\.tempos_atracacao_paralisacao\b")
    achados = [
        str(p) for p in APP.rglob("*.py") if p != Path(__file__) and bruta.search(p.read_text(encoding="utf-8"))
    ]
    assert achados == []
