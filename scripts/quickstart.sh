#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="333"
SKILL_SLUG="reb-construction-permit-procedure"
REPO_URL="https://github.com/vbc-official/reb-construction-permit-procedure.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Giấy tờ hợp pháp về đất đai" "Giấy chứng nhận quyền sử dụng đất đúng mục đích xây dựng, không tranh chấp; nếu là đất thuê phải có hợp đồng thuê và văn bản chấp thuận của chủ đất."
  printf '  - %s: %s\n' "Loại công trình và quy mô" "Nhà ở riêng lẻ hay công trình dự án/công nghiệp; tổng diện tích sàn, chiều cao, số tầng hầm/nổi và vị trí xây dựng."
  printf '  - %s: %s\n' "Bộ bản vẽ thiết kế xin GPXD" "Bản vẽ mặt bằng vị trí công trình trên lô đất, mặt bằng các tầng, các mặt đứng, mặt cắt chính, mặt bằng móng và sơ đồ đấu nối hạ tầng."
  printf '  - %s: %s\n' "Hồ sơ năng lực đơn vị thiết kế & thẩm duyệt liên quan" "Chứng chỉ năng lực hoạt động xây dựng của tổ chức thiết kế, chứng chỉ hành nghề KTS/KS chủ trì; văn bản thẩm duyệt PCCC và ĐTM (nếu thuộc diện phải có)."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Đơn đề nghị cấp/điều chỉnh/gia hạn GPXD theo đúng mẫu Nghị định 15/2021/NĐ-CP."
  printf '%s\n' "2. [ ] Checklist kiểm tra 2 bộ bản vẽ thiết kế xin phép và hồ sơ năng lực tư vấn."
  printf '%s\n' "3. [ ] Bản cam kết bảo đảm an toàn công trình lân cận (nếu xây chen/có hầm)."
  printf '%s\n' "4. [ ] Mẫu Thông báo khởi công xây dựng gửi UBND cấp xã trước khi thi công."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
