# Recruitment System

## 환경 설정

프로젝트 루트에서 예제 환경 변수 파일을 복사합니다.

```bash
cp .env.example .env
```

`.env`의 `MYSQL_ROOT_PASSWORD`와 `MYSQL_PASSWORD`를 원하는 값으로 변경한 뒤 실행합니다.

```bash
docker compose up --build
```

환경 변수는 MySQL과 API의 데이터베이스 접속 설정에 사용됩니다.

| 변수 | 설명 |
| --- | --- |
| `MYSQL_ROOT_PASSWORD` | MySQL root 계정 비밀번호 |
| `MYSQL_DATABASE` | 사용할 데이터베이스 이름 |
| `MYSQL_USER` | API가 사용할 MySQL 계정 |
| `MYSQL_PASSWORD` | API MySQL 계정 비밀번호 |
| `TEST_DB_NAME` | 테스트용 데이터베이스 이름 |