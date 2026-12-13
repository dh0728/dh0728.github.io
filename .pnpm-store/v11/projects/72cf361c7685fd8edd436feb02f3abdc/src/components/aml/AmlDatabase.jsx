import opsImg from "../../assets/images/aml_ops.png";
import ProjectFeature from "../ProjectFeature";
import ProjectFigure from "../ProjectFigure";

const AmlDatabase = () => (
  <ProjectFeature
    title="DB 이전과 환경별 설정 관리"
    description="기존 PostgreSQL의 버전·스키마·계정·Flyway 이력을 확인하고 RDS로 이전했습니다. 접속 계정과 비밀값은 환경별로 관리했습니다."
    items={[
      { title: "백업과 복원 검증", description: "개발·운영 DB의 덤프를 생성해 파일 읽기 검사와 체크섬 검증을 수행하고, 복원한 스키마와 Flyway 이력을 배포할 코드와 대조했습니다." },
      { title: "앱·분석 계정 권한 분리", description: "개발·운영별 앱 계정과 분석 계정을 생성했습니다. 개발 분석 계정의 조회·처리 권한과 민감 정보 접근 차단 여부를 실제 SQL로 확인했습니다." },
      { title: "인증서와 비밀값 관리", description: "RDS 연결에 sslmode=verify-full을 적용하고 CA 인증서를 컨테이너에 읽기 전용으로 연결했습니다. 비밀번호·토큰은 Parameter Store에서 조회합니다." },
    ]}
    tags={["RDS PostgreSQL", "pg_dump / pg_restore", "Flyway", "TLS", "Parameter Store", "IAM"]}
  >
    <ProjectFigure src={opsImg} alt="Cloudflare, Parameter Store, CloudWatch, IAM Role·SSM, RDS 백업으로 구성한 보안·운영·관측 요소" caption="보안·운영 구성 · 비밀값, 접근 권한, 백업" />
  </ProjectFeature>
);

export default AmlDatabase;
