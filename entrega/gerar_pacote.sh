#!/bin/sh
# Gera o pacote de código-fonte da entrega final a partir do que está no Git.
# Uso (na raiz do repositório):  sh entrega/gerar_pacote.sh [ref]
#   ref: branch, tag ou commit (padrão: HEAD)
# Saída: entrega/T6BA6-AventuraFinanceira-codigo-fonte.zip
#
# O pacote leva o código e os arquivos de projeto (Verilog, .qar, simulações,
# firmware, backend, front-end, caixa e material da Feira). Ficam de fora os
# relatórios semanais e os slides, que são grandes e já vão como documentos
# próprios, e esta pasta de entrega.
set -eu
REF="${1:-HEAD}"
RAIZ=$(git rev-parse --show-toplevel)
SAIDA="$RAIZ/entrega/T6BA6-AventuraFinanceira-codigo-fonte.zip"
cd "$RAIZ"
rm -f "$SAIDA"
git archive --format=zip --prefix=T6BA6-AventuraFinanceira/ -o "$SAIDA" "$REF" -- \
  . ':(exclude)entrega' ':(exclude)docs/relatorios' ':(exclude)apresentacao/pitch/*.pptx'
echo "Pacote gerado: $SAIDA ($(du -h "$SAIDA" | cut -f1))"
