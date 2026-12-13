import cicdImg from "../../assets/images/aml_cicd.png";
import ProjectFeature from "../ProjectFeature";
import ProjectFigure from "../ProjectFigure";

const AmlCicd = () => (
  <ProjectFeature
    title="커밋부터 배포 검증까지 연결"
    description="GitHub Actions에서 API·웹 이미지를 빌드해 ECR에 저장하고, SSM으로 백엔드와 프론트에 순차 배포하도록 구성했습니다. 운영 환경에는 Blue/Green 전환을 적용했습니다."
    items={[
      { title: "OIDC 기반 AWS 인증", description: "GitHub Actions가 환경별 IAM 역할을 사용하도록 구성하고, 배포에 필요한 ECR·S3·SSM 권한을 역할별로 관리했습니다." },
      { title: "배포 버전과 산출물 검증", description: "커밋 SHA로 이미지 버전을 구분하고 운영 배포에는 이미지 Digest를 기록했습니다. S3 배포 파일은 SHA-256 체크섬을 대조해 확인했습니다." },
      { title: "헬스체크와 복구 절차", description: "새 컨테이너와 Nginx 경유 응답을 확인한 뒤 배포를 확정합니다. 배포 ID별 상태와 이전 릴리스를 기록해 실패한 단계에 따라 복구하도록 구현했습니다." },
    ]}
    tags={["GitHub Actions", "OIDC", "ECR", "S3", "SSM", "Docker Compose", "Nginx"]}
  >
    <ProjectFigure src={cicdImg} alt="GitHub 병합부터 GitHub Actions, Amazon ECR, Systems Manager를 거쳐 백엔드·프론트 EC2에 배포하는 파이프라인" caption="배포 파이프라인 · 이미지 빌드부터 순차 배포까지" />
  </ProjectFeature>
);

export default AmlCicd;
