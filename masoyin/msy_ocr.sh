#!/bin/bash
# 对 masoyin/msy-pdf/ 下每个 PDF 取前 3 页做缅文 OCR。
#   输入：masoyin/msy-pdf/<类别>/<名>.pdf          （masoyin/msy_download.py 下载，不提交）
#   输出：masoyin/msy-ocr/<类别>/<名>_p1.txt … _p3.txt（提交）
# 需要：poppler-utils（pdftoppm）、tesseract-ocr + tesseract-ocr-mya
# 已有输出的页跳过；页图只放临时目录，不保留。
# 用法：masoyin/msy_ocr.sh [并行数，默认 2]
set -u
cd "$(dirname "$0")"          # 在 masoyin/ 下工作：msy-pdf/、msy-ocr/ 都在这里
JOBS="${1:-2}"
command -v pdftoppm >/dev/null || { echo "缺少 pdftoppm（apt install poppler-utils）"; exit 1; }
tesseract --list-langs 2>/dev/null | grep -qx mya || { echo "缺少 tesseract 缅文语言包（apt install tesseract-ocr tesseract-ocr-mya）"; exit 1; }

ocr_one() {
  pdf="$1"
  rel="${pdf#msy-pdf/}"; rel="${rel%.pdf}"
  out="msy-ocr/$rel"
  [ -s "${out}_p3.txt" ] || [ -e "${out}_done" ] && exit 0
  mkdir -p "$(dirname "$out")"
  tmp=$(mktemp -d)
  pdftoppm -f 1 -l 3 -r 300 -gray -png "$pdf" "$tmp/p" 2>/dev/null
  n=0
  for img in $(ls "$tmp"/p-*.png 2>/dev/null | sort); do
    n=$((n + 1))
    OMP_THREAD_LIMIT=1 tesseract "$img" - -l mya 2>/dev/null > "${out}_p${n}.txt"
  done
  rm -rf "$tmp"
  [ "$n" -eq 0 ] && echo "无法渲染：$pdf" >&2
  [ "$n" -gt 0 ] && [ "$n" -lt 3 ] && touch "${out}_done"   # 不足 3 页的 PDF 记为已完成
  echo "$rel ($n 页)"
}
export -f ocr_one

find msy-pdf -name '*.pdf' -print0 | sort -z | xargs -0 -n1 -P"$JOBS" bash -c 'ocr_one "$0"'
echo "OCR 完成：$(find msy-ocr -name '*_p1.txt' 2>/dev/null | wc -l) 个 PDF"
