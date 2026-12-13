import gpuImg from "../../assets/images/aml_gpu.png";
import ProjectFeature from "../ProjectFeature";
import ProjectFigure from "../ProjectFigure";

const AmlGpu = () => (
  <ProjectFeature
    title="외부 추론 서버를 서비스에 연결"
    description="AWS 백엔드에서 외부 GPU 추론 서버를 호출할 수 있도록 네트워크와 인증 환경을 구성했습니다. 모델 코드 개발과 구분해 추론 서버의 실행·접근 경로·입출력 연결을 담당했습니다."
    items={[
      { title: "HTTPS와 토큰 인증", description: "KubeSphere의 NodePort와 Nginx를 연결해 HTTPS 요청을 내부 추론 API로 전달했습니다. 백엔드에서는 CA 인증서와 Bearer 토큰으로 서버와 요청을 인증합니다." },
      { title: "파일 전달과 결과 반영 검증", description: "S3 Presigned URL로 입력·결과 파일 전달 경로를 연결하고, 데모 입력으로 추론 결과의 S3 저장과 DB 반영 값이 일치하는지 확인했습니다." },
      { title: "GPU 실행 환경 이전", description: "KubeSphere에서 네이버 클라우드 GPU 서버로 이전하는 환경을 구성했습니다. 대상별 URL·토큰·CA 설정을 분리하고 프로세스는 systemd로 실행합니다." },
    ]}
    tags={["KubeSphere", "Nginx", "HTTPS", "Bearer Token", "S3 Presigned URL", "NCP", "systemd"]}
  >
    <ProjectFigure src={gpuImg} alt="백엔드 EC2에서 NAT Gateway를 거쳐 NAVER Cloud GPU 서버의 추론 API를 호출하는 연결 구조" caption="외부 GPU 연동 · NAT Gateway를 거친 추론 요청과 결과 업로드" />
  </ProjectFeature>
);

export default AmlGpu;
