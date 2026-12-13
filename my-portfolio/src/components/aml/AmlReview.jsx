import { Network, Server, Wrench } from "lucide-react";
import ProjectReview from "../ProjectReview";

const AmlReview = () => (
  <ProjectReview
    title="서버 구축에서 운영 흐름을 이해하는 경험으로"
    steps={[
      { icon: Server, title: "서버 구성", detail: "EC2·RDS 분리" },
      { icon: Network, title: "서비스 연결", detail: "네트워크·권한·인증" },
      { icon: Wrench, title: "장애 분석과 복구", detail: "단계별 원인 확인" },
    ]}
    nextStep={{ title: "배포 성공 이후의 검증 확장하기", tags: ["통합 검증", "재부팅 복구 시험", "롤백 범위"] }}
    reflection={{
      title: "구성 요소 사이의 연결 이해",
      description: "인프라를 이전하면서 서버 생성뿐 아니라 네트워크, 권한, 인증서, DB 버전, 배포 순서가 함께 맞아야 서비스가 동작한다는 점을 배웠습니다. 배포 실패 시에는 컨테이너 상태, 프록시 응답, DB 로그와 IAM 권한을 나눠 확인하며 원인을 좁혔습니다.",
    }}
    regret={{
      title: "배포 성공과 기능 정상 동작의 차이",
      description: "HTTP 헬스체크 성공과 실제 업무 기능의 정상 동작은 별개임을 경험했습니다. 이후에는 로그인·파일 처리·GPU 추론·DB 결과 반영을 연결한 통합 검증과 재부팅 복구 시험을 보완하고, 애플리케이션 롤백과 DB 변경의 복구 범위도 함께 고려하겠습니다.",
    }}
  />
);

export default AmlReview;
