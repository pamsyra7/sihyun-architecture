import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from sihyun_arch.checklist import generate_checklist, PERMIT_RULES


def test_checklist_치유농장():
    project = {"name": "테스트농장", "types": ["치유농장"]}
    result = generate_checklist(project)
    assert len(result) > 0
    assert "치유농업사 자격증 보유 여부" in result


def test_checklist_복합유형():
    project = {"name": "복합시설", "types": ["치유농장", "에너지평가"]}
    result = generate_checklist(project)
    # 두 유형 항목이 모두 포함되어야 함
    assert any("에너지" in item for item in result)
    assert any("치유농업사" in item for item in result)


def test_중복제거():
    project = {"name": "중복테스트", "types": ["치유농장", "치유농장"]}
    result = generate_checklist(project)
    assert len(result) == len(set(result))


if __name__ == "__main__":
    test_checklist_치유농장()
    test_checklist_복합유형()
    test_중복제거()
    print("✅ 모든 테스트 통과")
