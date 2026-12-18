#!/usr/bin/env python3
"""Python runner and input validator for reb-construction-permit-procedure."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "333",
  "slug": "reb-construction-permit-procedure",
  "title": "Chuẩn bị hồ sơ xin Giấy phép xây dựng và điều chỉnh giấy phép",
  "description": "Hướng dẫn kiểm tra đối tượng phải xin phép hoặc được miễn Giấy phép xây dựng (GPXD), chuẩn bị bộ hồ sơ pháp lý - bản vẽ thiết kế xin cấp mới, điều chỉnh hoặc gia hạn GPXD theo Luật Xây dựng.",
  "category": "Bất động sản, Xây dựng & Đấu thầu",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Giấy tờ hợp pháp về đất đai",
      "detail": "Giấy chứng nhận quyền sử dụng đất đúng mục đích xây dựng, không tranh chấp; nếu là đất thuê phải có hợp đồng thuê và văn bản chấp thuận của chủ đất."
    },
    {
      "field": "Loại công trình và quy mô",
      "detail": "Nhà ở riêng lẻ hay công trình dự án/công nghiệp; tổng diện tích sàn, chiều cao, số tầng hầm/nổi và vị trí xây dựng."
    },
    {
      "field": "Bộ bản vẽ thiết kế xin GPXD",
      "detail": "Bản vẽ mặt bằng vị trí công trình trên lô đất, mặt bằng các tầng, các mặt đứng, mặt cắt chính, mặt bằng móng và sơ đồ đấu nối hạ tầng."
    },
    {
      "field": "Hồ sơ năng lực đơn vị thiết kế & thẩm duyệt liên quan",
      "detail": "Chứng chỉ năng lực hoạt động xây dựng của tổ chức thiết kế, chứng chỉ hành nghề KTS/KS chủ trì; văn bản thẩm duyệt PCCC và ĐTM (nếu thuộc diện phải có)."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Xác định đối tượng miễn GPXD và thẩm quyền cấp phép",
      "actions": [
        "Kiểm tra công trình có thuộc diện được miễn GPXD theo Khoản 2 Điều 89 Luật Xây dựng sửa đổi 2020 hay không (ví dụ: công trình thuộc dự án đã được cơ quan chuyên môn thẩm định thiết kế triển khai sau thiết kế cơ sở, nhà ở riêng lẻ dưới 7 tầng thuộc dự án có quy hoạch 1/500 đã duyệt).",
        "Xác định đúng cơ quan cấp phép: UBND cấp huyện (nhà ở riêng lẻ, công trình cấp III-IV) hay Sở Xây dựng / Ban quản lý KCN (công trình cấp I-II, công trình trong KCN)."
      ]
    },
    {
      "stepTitle": "Kiểm tra điều kiện quy hoạch, mật độ và PCCC trước khi vẽ hồ sơ",
      "actions": [
        "Đối chiếu chỉ tiêu quy hoạch (chỉ giới đường đỏ, chỉ giới xây dựng, khoảng lùi, mật độ xây dựng, chiều cao tối đa, cốt nền) theo Quy chuẩn QCVN 01:2021/BXD.",
        "Hoàn tất thủ tục thẩm duyệt thiết kế về PCCC và báo cáo đánh giá tác động môi trường/giấy phép môi trường (nếu công trình thuộc danh mục bắt buộc) trước khi nộp hồ sơ GPXD."
      ]
    },
    {
      "stepTitle": "Hoàn thiện thành phần hồ sơ xin cấp mới hoặc điều chỉnh GPXD",
      "actions": [
        "Soạn Đơn đề nghị cấp GPXD (hoặc điều chỉnh GPXD) theo mẫu tại Nghị định 15/2021/NĐ-CP.",
        "Kiểm tra chữ ký, đóng dấu của chủ đầu tư và đơn vị tư vấn thiết kế trên 02 bộ bản vẽ thiết kế, kèm bản cam kết bảo đảm an toàn đối với công trình liền kề (nếu xây chen hoặc có tầng hầm)."
      ]
    },
    {
      "stepTitle": "Nộp hồ sơ tại Bộ phận Một cửa và theo dõi xử lý",
      "actions": [
        "Nộp hồ sơ trực tiếp hoặc qua Cổng dịch vụ công trực tuyến cấp tỉnh; nhận giấy biên nhận hẹn ngày kiểm tra thực địa và trả kết quả.",
        "Phối hợp với cán bộ thụ lý tiếp thu, giải trình hoặc chỉnh sửa bản vẽ kịp thời nếu có thông báo yêu cầu bổ sung (thời hạn giải quyết thông thường 15 ngày đối với nhà ở riêng lẻ, 20 ngày đối với công trình khác)."
      ]
    },
    {
      "stepTitle": "Nhận GPXD và làm thủ tục thông báo khởi công",
      "actions": [
        "Kiểm tra kỹ thông số diện tích, số tầng, chiều cao, cốt nền ghi trên GPXD ngay khi nhận.",
        "Gửi Thông báo ngày khởi công kèm bản sao GPXD đến UBND cấp xã và cơ quan quản lý trật tự xây dựng trước khi khởi công tối thiểu 03 ngày làm việc."
      ]
    }
  ],
  "rules": [
    "Thời hạn hiệu lực của GPXD: 12 tháng kể từ ngày cấp; được gia hạn tối đa 02 lần, mỗi lần 12 tháng (phải nộp hồ sơ gia hạn trước khi hết hạn tối thiểu 30 ngày).",
    "Mật độ xây dựng thuần tối đa của nhà ở riêng lẻ tại đô thị tuân theo bảng tra QCVN 01:2021/BXD (ví dụ: lô đất <= 90m2 tối đa 100%, 100m2 tối đa 90%, 200m2 tối đa 70%).",
    "Điều chỉnh GPXD bắt buộc thực hiện trước khi thi công phần nội dung thay đổi đối với: thay đổi hình thức kiến trúc mặt ngoài, thay đổi vị trí/diện tích xây dựng, thay đổi quy mô/số tầng/chiều cao, hoặc thay đổi kết cấu chịu lực chính."
  ],
  "pitfalls": [
    "Thi công trước rồi mới xin điều chỉnh GPXD dẫn đến bị lập biên bản vi phạm trật tự xây dựng, phạt tiền và buộc tháo dỡ phần sai phép.",
    "Thiếu văn bản thẩm duyệt PCCC hoặc cam kết an toàn nhà liền kề khi đào hầm khiến hồ sơ bị trả lại nhiều lần.",
    "Không gửi thông báo khởi công trước 03 ngày làm việc hoặc không treo biển báo công trình tại hiện trường."
  ],
  "checklist": [
    "Đơn đề nghị cấp/điều chỉnh/gia hạn GPXD theo đúng mẫu Nghị định 15/2021/NĐ-CP.",
    "Checklist kiểm tra 2 bộ bản vẽ thiết kế xin phép và hồ sơ năng lực tư vấn.",
    "Bản cam kết bảo đảm an toàn công trình lân cận (nếu xây chen/có hầm).",
    "Mẫu Thông báo khởi công xây dựng gửi UBND cấp xã trước khi thi công."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
