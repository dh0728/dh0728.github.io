import { Bell, Search, Upload } from "lucide-react";
import serviceFlowImg from "../../assets/images/aml_service_flow.png";
import ProjectOverview from "../ProjectOverview";
import ProjectFigure from "../ProjectFigure";

const AmlOverView = () => (
  <ProjectOverview
    title="거래 데이터에서 자금세탁 의심 거래를 찾는 모니터링 시스템"
    description="금융기관의 거래 데이터를 받아 규칙과 그래프 신경망(GNN) 모델로 자금세탁 의심 거래를 분석하고, 결과를 웹 화면에서 조회하는 시스템입니다. 인공지능사관학교 기업연계 프로젝트로 진행했습니다."
    features={[
      { title: "거래 데이터 수신", icon: Upload, items: ["금융기관별 거래 CSV를 S3 Presigned URL로 업로드", "파일 검증·가명화·통합 후 모델 입력 파일 생성"] },
      { title: "의심 거래 분석", icon: Search, items: ["Rule Engine과 GNN 모델의 이진·유형 분류 추론", "Rule Hit과 Model Score를 결합"] },
      { title: "Alert 조회", icon: Bell, items: ["Alert 서브그래프 생성·저장", "웹 화면에서 분석 결과 조회"] },
    ]}
  >
    <ProjectFigure src={serviceFlowImg} alt="고객사 시스템의 거래 CSV 업로드부터 백엔드 처리, 외부 GPU 추론, 결과 저장까지의 요청 흐름도" caption="서비스 요청 및 거래 처리 흐름" />
  </ProjectOverview>
);

export default AmlOverView;
