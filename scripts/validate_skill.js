#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function renderFullPlaybook(payload) {
  const val = validateInput(payload || {});
  const out = [
    `# Playbook: [${SKILL_SPEC.id}] ${SKILL_SPEC.title}`,
    `Ready: ${val.ready} (${val.readinessPercent}%)`,
    "",
    "## Steps",
  ];
  SKILL_SPEC.workflowSteps.forEach((s, i) => {
    out.push(`${i + 1}. ${s.stepTitle}`);
    s.actions.forEach((a) => out.push(`   - ${a}`));
  });
  out.push("", "## Rules");
  SKILL_SPEC.rules.forEach((r) => out.push(`- ${r}`));
  return out.join("\n");
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
