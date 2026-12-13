import networkImg from "../../assets/images/aml_network.png";
import ProjectFeature from "../ProjectFeature";
import ProjectFigure from "../ProjectFigure";

const AmlInfra = () => (
  <ProjectFeature
    title="공개 영역과 내부 서비스 영역 분리"
    description="하나의 EC2에서 함께 실행하던 웹·API·DB를 역할별로 나누고, 통신 경로와 접근 범위를 구성했습니다."
    items={[
      { title: "서버 역할 분리", description: "새 AWS 계정으로 이전하면서 프론트 EC2, 프라이빗 백엔드 EC2, RDS로 분리했습니다." },
      { title: "서비스 간 접근 범위 설정", description: "프론트에서 백엔드로, 백엔드에서 RDS로 접근하도록 보안 그룹을 구성했습니다. 백엔드는 공인 IP 없이 실행하고 SSM 포트 포워딩으로 관리했습니다." },
      { title: "통신 대상별 경로 구성", description: "RDS는 VPC 내부 사설 네트워크로, S3는 Gateway Endpoint로 연결했습니다. 외부 GPU와 인터넷 통신에는 NAT Gateway를 사용해 고정된 출발지 IP로 통신합니다." },
      { title: "도메인과 HTTPS 전환", description: "Cloudflare DNS와 Origin 인증서를 설정하고 Full (strict)를 적용했습니다. 새 서버의 응답을 확인한 뒤 개발·운영 도메인을 단계적으로 전환했습니다." },
    ]}
    tags={["VPC", "EC2", "Security Group", "NAT Gateway", "S3 Endpoint", "SSM", "Cloudflare"]}
  >
    <ProjectFigure src={networkImg} alt="AWS VPC의 퍼블릭 서브넷 프론트 EC2, 프라이빗 서브넷 백엔드 EC2와 RDS, S3, NAT Gateway 구성도" caption="AWS 네트워크 구성 · 퍼블릭·프라이빗 서브넷과 통신 경로" />
  </ProjectFeature>
);

export default AmlInfra;
