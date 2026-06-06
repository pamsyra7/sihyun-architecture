# 시현건축 자동화 툴킷 (sihyun-architecture)

> 치유농장·건축 인허가 체크리스트 자동화 | GPT/Codex 기반 오픈소스 툴킷

---

## 소개

**시현건축사사무소**는 제주 1호 여성건축사이자 치유농업사 자격 보유자가 운영하는 건축사사무소입니다.

치유농장 설계·컨설팅 업무 중 발생하는 반복적인 인허가·인증 문서 처리를 GPT/Codex를 활용해 자동화했습니다.
도입 후 수작업 처리 시간 **60% 이상 단축** 효과를 실무에서 확인했으며,
동일한 문제를 겪는 소규모 건축사사무소와 치유농업 종사자들을 위해 오픈소스로 공개합니다.

---

## 주요 기능

- **인허가 체크리스트 자동 생성** — 프로젝트 유형(치유농장/교육시설/에너지평가)에 따라 자동 분류
- **Markdown 리포트 저장** — 설계 미팅·클라이언트 공유용 문서 즉시 생성
- **GPT 프롬프트 템플릿** — 에너지평가 보고서, 장애인VF 체크리스트 초안 자동화
- **CSV/JSON 일괄 처리** — 다수 프로젝트 동시 처리 지원

---

## 사용 방법

### 설치

```bash
git clone https://github.com/pamsyra7/sihyun-architecture.git
cd sihyun-architecture
pip install -e .
```

### 실행

```bash
# JSON 단일 프로젝트
python src/sihyun_arch/checklist.py examples/sample_project.json

# CSV 다중 프로젝트
python src/sihyun_arch/checklist.py examples/sample_projects.csv
```

### 출력 예시

```
✅ 리포트 저장 완료: output/제주_치유농장_A_20250606.md
```

---

## 프로젝트 구조

```
sihyun-architecture/
├── src/sihyun_arch/
│   └── checklist.py        # 핵심 자동화 로직
├── templates/
│   └── gpt_prompts.md      # GPT/Codex 프롬프트 템플릿
├── examples/
│   ├── sample_project.json
│   └── sample_projects.csv
├── tests/
│   └── test_checklist.py
└── pyproject.toml
```

---

## 적용 분야

| 서비스 | 자동화 내용 |
|--------|------------|
| 치유농장 설계 | 인허가 항목 자동 분류 |
| 에너지효율평가 | 보고서 초안 프롬프트 생성 |
| 장애인VF 인증 | 체크리스트 자동 생성 |
| 교육시설 인증 | 등급심사 준비 항목 정리 |

---

## 기여

이슈·PR 환영합니다. 소규모 건축사사무소, 치유농업 종사자, 농촌융복합 사업자 누구나 활용 가능합니다.

---

## 라이선스

MIT License

---

*제주특별자치도 기반 | 시현건축사사무소 | 제주 1호 여성건축사 김세지*
