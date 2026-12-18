<#
.SYNOPSIS
PowerShell runner for standalone skill repository reb-construction-permit-procedure.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/reb-construction-permit-procedure'
)

$ErrorActionPreference = 'Stop'
$SkillId = '333'
$SkillSlug = 'reb-construction-permit-procedure'
$RepoUrl = 'https://github.com/vbc-official/reb-construction-permit-procedure.git'

$RequiredInputs = @(
    @{ Field = 'Giấy tờ hợp pháp về đất đai'; Detail = 'Giấy chứng nhận quyền sử dụng đất đúng mục đích xây dựng, không tranh chấp; nếu là đất thuê phải có hợp đồng thuê và văn bản chấp thuận của chủ đất.' },
    @{ Field = 'Loại công trình và quy mô'; Detail = 'Nhà ở riêng lẻ hay công trình dự án/công nghiệp; tổng diện tích sàn, chiều cao, số tầng hầm/nổi và vị trí xây dựng.' },
    @{ Field = 'Bộ bản vẽ thiết kế xin GPXD'; Detail = 'Bản vẽ mặt bằng vị trí công trình trên lô đất, mặt bằng các tầng, các mặt đứng, mặt cắt chính, mặt bằng móng và sơ đồ đấu nối hạ tầng.' },
    @{ Field = 'Hồ sơ năng lực đơn vị thiết kế & thẩm duyệt liên quan'; Detail = 'Chứng chỉ năng lực hoạt động xây dựng của tổ chức thiết kế, chứng chỉ hành nghề KTS/KS chủ trì; văn bản thẩm duyệt PCCC và ĐTM (nếu thuộc diện phải có).' }
)
$Checklist = @(
    'Đơn đề nghị cấp/điều chỉnh/gia hạn GPXD theo đúng mẫu Nghị định 15/2021/NĐ-CP.',
    'Checklist kiểm tra 2 bộ bản vẽ thiết kế xin phép và hồ sơ năng lực tư vấn.',
    'Bản cam kết bảo đảm an toàn công trình lân cận (nếu xây chen/có hầm).',
    'Mẫu Thông báo khởi công xây dựng gửi UBND cấp xã trước khi thi công.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Chuẩn bị hồ sơ xin Giấy phép xây dựng và điều chỉnh giấy phép'
            Category = 'Bất động sản, Xây dựng & Đấu thầu'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
