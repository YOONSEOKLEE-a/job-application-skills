# EgoLite 연결 절차

브라우저를 지정하지 않은 지원 작업은 EgoLite(ego(lite))의 공식 ego-browser 스킬로 수행한다. OS 기본 브라우저는 변경하지 않는다. 사용자가 다른 브라우저나 열린 탭을 지정하면 그 지시를 우선한다.

1. 현재 도구 목록과 `~/.agents/skills/ego-browser/SKILL.md` 등 설치 위치를 확인한다. 파일이 실제로 읽히는지 확인한다. 끊어진 링크, PATH 검색 결과, 과거 성공 기록만으로 연결 여부를 판정하지 않는다.
2. 공식 ego-browser 스킬을 읽고 설치 버전의 실행 방법과 권한을 따른다. 초기 설정 때는 전용 Space 하나에서 https://example.com 을 열어 실제 URL과 제목을 읽는다. 외부 개인 자료를 보내지 않는다. 일반 작업은 테스트 페이지 대신 요청한 공식 공고를 열어 확인한다. 기존 작업을 이어갈 때는 해당 Space와 탭을 먼저 찾는다.
3. 실행이 안 되면 [공식 Codex 가이드](https://www.egolite.ai/document/en/docs/codex)와 [Windows 시작 안내](https://lite.ego.app/document/en/docs/windows/quick-start)에 따라 설치, 첫 실행 설정, Codex 재시작과 `$ego-browser` 인식 중 필요한 단계만 안내한다. 사용자가 연결을 마치면 실제 페이지를 다시 확인한다. 다른 브라우저로 몰래 전환하지 않는다. 자료 정리와 오프라인 작성은 계속한다.
4. 연결 성공과 채용 사이트 로그인은 별개다. 다른 브라우저의 쿠키나 계정을 복사하지 않는다. 실제 로그인과 복구에는 연결된 도구가 지원하는 기능만 사용한다.
