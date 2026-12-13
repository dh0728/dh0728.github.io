const cases = [
  {
    title: "Nginx 전환 직후 헬스체크 실패",
    steps: [
      { label: "문제", text: "API 컨테이너는 정상 기동했지만 Nginx 전환 직후의 검사에서 배포가 실패했습니다." },
      { label: "원인 확인", text: "API 직접 응답과 프록시 경유 응답을 나눠 확인했습니다." },
      { label: "조치", text: "전환 시점의 일시적인 실패에 대응하도록 헬스체크 재시도 로직과 회귀 테스트를 추가했습니다." },
      { label: "검증", text: "수정 버전에서 API와 Nginx 경유 응답이 모두 정상임을 확인했습니다." },
    ],
  },
  {
    title: "배포 파일 재사용 과정의 S3 권한 오류",
    steps: [
      { label: "문제", text: "업로드 권한은 설정했지만, 기존 파일을 내려받아 체크섬을 비교하는 단계에서 AccessDenied가 발생했습니다." },
      { label: "원인 확인", text: "배포 코드가 수행하는 작업을 확인해 GetObject 권한 누락을 찾았습니다." },
      { label: "조치", text: "해당 환경의 배포 경로에 읽기 권한을 추가했습니다." },
      { label: "검증", text: "권한을 추가한 뒤 배포 성공을 확인했습니다." },
    ],
  },
];

const AmlTroubleshooting = () => (
  <div className="project-trouble">
    <div className="project-trouble__intro">
      <p className="project-eyebrow">MY CONTRIBUTION</p>
      <h3>실패 지점을 나눠 확인한 배포 문제</h3>
      <p>배포 과정에서 만난 문제를 문제 → 원인 확인 → 조치 → 검증 순서로 정리했습니다.</p>
    </div>
    <ul className="project-trouble__cases">
      {cases.map((item, index) => (
        <li key={item.title}>
          <div className="project-trouble__title"><span aria-hidden="true">0{index + 1}</span><h4>{item.title}</h4></div>
          <dl>
            {item.steps.map((step) => (
              <div key={step.label}>
                <dt>{step.label}</dt>
                <dd>{step.text}</dd>
              </div>
            ))}
          </dl>
        </li>
      ))}
    </ul>
  </div>
);

export default AmlTroubleshooting;
