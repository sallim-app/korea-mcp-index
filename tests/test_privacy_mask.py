"""개인정보 패턴 마스킹 — LICENSE의 약속이 answers/ 에도 지켜지는가(2026-12-11 야간 감사 F1).

계기: 마스킹 함수가 probe_quality.py에만 있었고 answers/를 만드는 rounds/*/assemble.py는
답변 원문을 그대로 써서 answers/golftop-booking.md에 '실명 010-xxxx-xxxx'가 5줄 실렸다.
"""
import os
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import privacy  # noqa: E402

# 휴대전화: 숫자 경계 안의 01X-XXX(X)-XXXX (하이픈·공백·점·붙여쓰기)
PHONE = re.compile(r"(?<!\d)01[016-9][- .]?\d{3,4}[- .]?\d{4}(?!\d)")


def test_answers_have_no_mobile_numbers():
    hits = []
    for f in sorted((ROOT / "answers").rglob("*.md")):
        for n, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
            if PHONE.search(line):
                hits.append(f"{f.relative_to(ROOT)}:{n}")
    assert not hits, f"answers/에 휴대전화 패턴 {len(hits)}건: {hits[:5]}"


def test_mask_hides_phone_but_not_long_numbers():
    assert privacy.mask("010-1234-5678") == "[전화]"
    assert privacy.mask("01098765432") == "[전화]"
    # 시가총액·밀리초 타임스탬프 한가운데를 전화번호로 잘라 먹지 않는다
    for n in ("142019702931000", "1783382400000", "2280081850368"):
        assert privacy.mask(n) == n
    assert privacy.mask("900101-1234567") == "[주민번호]"


def test_probe_quality_uses_shared_mask():
    import probe_quality
    assert probe_quality.mask is privacy.mask


def test_assemble_paths_go_through_mask(tmp_path):
    for script in sorted((ROOT / "rounds").glob("*/assemble.py")):
        d = tmp_path / script.parent.name
        (d / "runs" / "srv").mkdir(parents=True)
        out = d / "answers"
        out.mkdir()
        (d / "skip.txt").write_text("")
        (d / "names.tsv").write_text("c\t서버\tsrv\thttps://x.example/mcp\t서버\n")
        (d / "runs" / "srv" / "r1.md").write_text("예약: 담당 매니저 전화 — 이순신 010-9876-5432\n")
        env = dict(os.environ, MCPIDX_ROUND_DIR=str(d), MCPIDX_ANSWERS_DIR=str(out))
        r = subprocess.run([sys.executable, str(script)], env=env, capture_output=True, text=True)
        assert r.returncode == 0, r.stderr
        text = (out / "srv.md").read_text()
        assert "[성명] [전화]" in text and "이순신" not in text and not PHONE.search(text), script


# ── 연락처 문맥의 성명(2026-12-11 · T-2026W50-64) ─────────────────────────────
# 계기: 번호만 가려 answers/golftop-booking.md에 '담당 매니저 전화 — <실명> [전화]' 5줄이 공개 main에 남았다.


def test_mask_hides_name_next_to_contact():
    assert privacy.mask("예약: 담당 매니저 전화 — 이순신 010-9876-5432") == "예약: 담당 매니저 전화 — [성명] [전화]"
    assert privacy.mask("김민수 매니저 010-1111-2222") == "[성명] 매니저 [전화]"
    assert privacy.mask("담당자: 홍길동(010-1234-5678)") == "담당자: [성명]([전화])"
    assert privacy.mask("문의 010-1234-5678 (강감찬)") == "문의 [전화] ([성명])"
    assert privacy.mask("남궁민수: a@b.kr") == "[성명]: [이메일]"
    # 이미 번호가 가려진 파일에 재적용해도 성명을 잡는다(멱등)
    assert privacy.mask("전화 — 이순신 [전화]") == "전화 — [성명] [전화]"
    assert privacy.mask(privacy.mask("이순신 010-9876-5432")) == "[성명] [전화]"
    # predeploy codex 지적(2026-12-11): 붙여 쓴 호칭·마크다운 강조·연락처 뒤 콜론
    assert privacy.mask("홍길동매니저 010-1234-5678") == "[성명]매니저 [전화]"
    assert privacy.mask("**홍길동**: 010-1234-5678") == "**[성명]**: [전화]"
    assert privacy.mask("010-1234-5678: 홍길동") == "[전화]: [성명]"
    assert privacy.mask("담당자 김민수\n010-1234-5678") == "담당자 [성명]\n[전화]"   # 이름·번호가 연속된 두 줄
    assert privacy.mask("- 담당: 김민수\n- 전화: 010-1234-5678") == "- 담당: [성명]\n- 전화: [전화]"
    assert privacy.mask("김청 010-1234-5678") == "[성명] [전화]"
    assert privacy.mask("김민역 010-1234-5678") == "[성명] [전화]"
    # predeploy codex 61b14096: 조사를 떼면 제외어가 되는 실명('이상은'→'이상')도 가린다
    assert privacy.mask("이상은 010-1234-5678") == "[성명] [전화]"
    assert privacy.mask("이상은: a@b.kr") == "[성명]: [이메일]"
    # predeploy codex 05ddcaf5: 이름과 '전화번호' 표지가 연속된 두 줄
    assert privacy.mask("담당자 김민수\n전화번호 010-1234-5678") == "담당자 [성명]\n전화번호 [전화]"
    assert privacy.mask("(010-1234-5678) 홍길동") == "([전화]) [성명]"
    assert privacy.mask("전화 010-1234-5678 홍길동매니저") == "전화 [전화] [성명]매니저"
    assert privacy.mask("홍길동\n-- 전화: 010-1234-5678") == "[성명]\n-- 전화: [전화]"   # 2자 실명은 장소 접미사 규칙에 안 걸린다


def test_mask_keeps_non_name_words_and_distant_names():
    for s in ("고객센터 010-1234-5678", "대표 010-1234-5678", "문의는 a@b.kr 로",
              "연락처로 010-1234-5678", "[전화] 문의 바랍니다",
              "서울 010-1234-5678", "강남점 010-1234-5678", "평일 010-1234-5678",
              "시청 010-1234-5678", "안양시청 010-1234-5678",
              "강남역 010-1234-5678", "부산역 [전화]", "010-1234-5678 지역담당자", "예약 마감 010-1234-5678", "전화: 010-1234-5678\n* 강수량 10mm"):   # 줄바꿈 너머 항목은 안 가린다
        assert "[성명]" not in privacy.mask(s), s
    # 연락처와 떨어진 이름(뉴스 제목의 공인 등)은 그대로
    t = '"김민석 이겼지만…" 정청래 뒤끝에 박지원'
    assert privacy.mask(t) == t
    # 구분자 정규식이 긴 공백에서 역추적 폭주하지 않는다(predeploy codex 2026-12-11)
    import time
    t0 = time.perf_counter()
    privacy.mask("홍길동" + " " * 20000 + "끝")
    assert time.perf_counter() - t0 < 1.0
    # 이름 다음 줄 '전화' 표지 뒤 긴 공백(연락처 없음)에서도 제곱 시간이 안 난다(predeploy codex 61b14096 :45)
    t0 = time.perf_counter()
    privacy.mask("김민수\n전화" + " " * 40000 + "x")
    assert time.perf_counter() - t0 < 0.5
    assert privacy.mask(t) == t


def test_answers_have_no_name_next_to_masked_contact():
    """answers/ 전체에 mask()를 다시 걸어도 바뀌는 게 없어야 한다 — 성명 규칙 이후 재적용 누락 감지."""
    changed = [str(f.relative_to(ROOT)) for f in sorted((ROOT / "answers").rglob("*.md"))
               if privacy.mask(t := f.read_text(encoding="utf-8")) != t]
    assert not changed, f"answers/에 마스킹 미적용 파일: {changed[:5]}"
