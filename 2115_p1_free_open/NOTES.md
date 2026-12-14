# 2115 P1 전면 무료 개방 — 작업 노트 (2026-12-14 밤)

승인: 회장님 `#111224` (지뮤 권고안대로 KML 포함 전면 무료, 101+8 표준, P1부터).

## 확정 카피 (단일 소스)

| 항목 | EN | JA | TW(繁) | CN(简) | ES |
|---|---|---|---|---|---|
| 무료 범위 | 109 places, 39 phrases, every tool — all free, no sign-up, no payment | 109か所・39フレーズ・全ツール——登録も支払いもなく、すべて無料 | 109 處地點、39 句用語、全部工具——完全免費，免註冊、免付費 | 109 处地点、39 句用语、全部工具——完全免费，免注册、免付费 | 109 lugares, 39 frases y todas las herramientas: todo gratis, sin registro ni pago |
| 검증 주기 | 109 of 109 verified — 101 re-checked daily, the other 8 street-level anchors weekly | 109か所すべて確認済み——101か所は毎日、残り8か所は毎週 | 109 處全部查核——101 處每日、其餘 8 處每週 | 109 处全部核验——101 处每日、其余 8 处每周 | 109 de 109 verificados: 101 a diario, los otros 8 cada semana |

## 폐기 문구 (grep 0건 목표)
무료 9곳 / 9 free / 9 open free / nine of the 109 / 免費預覽 / 免费预览 / 無料プレビュー / Free preview / 잠금 100곳 / the other 100 / Unlock all / Buy pass / Get this pass / パスを購入 / Comprar el pase / $2.99·$4.99·$6.99 판매 카드

## 구현 결정
1. `assets/ktb-pass-config.js` mode → `off` (패스 UI·배너·결제 전면 휴면, Worker·Creem 상품은 보존).
2. `ktb-pass-gate.js` → 게이팅 비활성(파일은 남겨 404 없음).
3. `hub/speak/speak.js` → 39문장 전부 일반 카드로 렌더(잠금 카드 제거).
4. `hub/nearby/nearby.js` → spots.json(전체 109) 고정 사용, freePreview 잠금 로직 무력화, 상세는 rich 파일 lazy 로드.
5. `hub/data/rich/{no}.json` 109개 — `work/spots_109_rich/all_109_merged.json`(rich-v3, 5개 언어)에서 생성. 목록 파일(spots.json)은 497KB 그대로, 상세 1건당 ~14KB만 받는다.
6. `.kml` → 사이트 트리에 정적 파일로 두고 원클릭 다운로드 (`/free/Korea_Local_Guide_Spots_109.kml`).
7. `#ktb-pass` 앵커 → "109 places & tools — free" + KML 다운로드 섹션(정적 마크업, 5개 언어).
8. 도구 결제 CTA(ktb-tool-pass-cta.js)·하우스 배너 → 무료 안내로 교체.
