import ProjectHeader from "../../components/ProjectHeader";
import SectionPage from "../../components/SectionPage";
import AmlHeader from "../../components/aml/AmlHeader";
import AmlOverView from "../../components/aml/AmlOverView";
import AmlInfra from "../../components/aml/AmlInfra";
import AmlCicd from "../../components/aml/AmlCicd";
import AmlDatabase from "../../components/aml/AmlDatabase";
import AmlGpu from "../../components/aml/AmlGpu";
import AmlTroubleshooting from "../../components/aml/AmlTroubleshooting";
import AmlReview from "../../components/aml/AmlReview";

const sections = [
  { id: "header", label: "HEADER", title: "AML Monitoring", subtitle: "그래프 신경망 기반 자금세탁 모니터링 시스템", className: "project-header-section", content: <AmlHeader /> },
  { id: "overview", label: "OVERVIEW", title: "OVERVIEW", content: <AmlOverView /> },
  { id: "infra", label: "INFRASTRUCTURE", title: "INFRASTRUCTURE", content: <AmlInfra /> },
  { id: "cicd", label: "CI/CD", title: "CI/CD", content: <AmlCicd /> },
  { id: "database", label: "DATABASE & CONFIG", title: "DATABASE & CONFIG", content: <AmlDatabase /> },
  { id: "gpu", label: "GPU INTEGRATION", title: "GPU INTEGRATION", content: <AmlGpu /> },
  { id: "troubleshooting", label: "TROUBLESHOOTING", title: "TROUBLESHOOTING", content: <AmlTroubleshooting /> },
  { id: "review", label: "REVIEW", title: "REVIEW", content: <AmlReview /> },
];
const implementSections = ["infra", "cicd", "database", "gpu", "troubleshooting"];

const AmlPage = () => <SectionPage sections={sections} Header={ProjectHeader} implementSections={implementSections} />;

export default AmlPage;
