import architectureImg from "../../assets/images/aml_architecture.png";
import ProjectIntro from "../ProjectIntro";
import ProjectFigure from "../ProjectFigure";

const AmlHeader = () => (
  <ProjectIntro
    title="웹 서비스와 GPU 추론 환경을 연결하는 인프라 구성"
    period="2026.08.01 ~ 2026.12.11"
    team="5인 프로젝트"
    role="PM · Infra · AI"
    contribution="25%"
    tech={["AWS", "Docker Compose", "Nginx", "GitHub Actions", "PostgreSQL", "Cloudflare"]}
    github="https://github.com/dh0728/money_laundry"
    responsibilities={[
      { title: "인프라 구조 개선", items: ["단일 EC2 구성을 프론트 EC2·백엔드 EC2·RDS로 분리", "퍼블릭·프라이빗 서브넷과 통신 경로 구성"] },
      { title: "배포 자동화", items: ["개발·운영 환경별 이미지 빌드와 서버 배포", "운영 환경 Blue/Green 전환 구성"] },
      { title: "접근 권한과 설정 관리", items: ["보안 그룹·IAM 역할 분리, SSM 접속", "Parameter Store로 비밀값 관리"] },
      { title: "외부 GPU 연동", items: ["HTTPS·토큰 인증으로 추론 서버 연결", "S3 Presigned URL로 입력·결과 파일 전달"] },
    ]}
  >
    <ProjectFigure src={architectureImg} alt="자금세탁 모니터링 시스템의 CI/CD, 서비스 요청 처리, 보안·운영 구성을 담은 인프라 아키텍처" caption="인프라 아키텍처 · CI/CD, 서비스 요청 처리, 보안·운영" />
  </ProjectIntro>
);

export default AmlHeader;
