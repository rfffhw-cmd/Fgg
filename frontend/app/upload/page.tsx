import { ProjectForm } from '@/components/project-form';
import { SectionCard } from '@/components/ui';

export default function UploadPage() {
  return (
    <section className="page-section">
      <div className="container">
        <div style={{ marginBottom: 20 }}>
          <div className="badge">إنشاء مشروع دبلجة متقدم</div>
          <h1 className="page-title">ارفع أي فيديو وحدد اللغات والأصوات والشخصيات</h1>
          <p className="lead">الواجهة الآن مهيأة لمشاريع الأفلام والمشاهد متعددة الشخصيات: اكتشاف تلقائي للغة المصدر، إخراج إلى الإنجليزية والعربية والإسبانية، فصل المتحدثين، ومزامنة سريعة لكل شخصية.</p>
        </div>

        <div className="upload-grid">
          <SectionCard title="بيانات المشروع" subtitle="هذه الاستمارة ترسل إعدادات دبلجة متعددة اللغات ومتعددة الشخصيات إلى FastAPI">
            <ProjectForm />
          </SectionCard>

          <div className="side-stack">
            <SectionCard title="ما هو الجاهز الآن؟" subtitle="موجود فعليًا داخل الكود">
              <div className="notes-list">
                <div className="note-item">واجهة Next.js متعددة الصفحات</div>
                <div className="note-item">API لإنشاء وعرض المشاريع ورفع الفيديو</div>
                <div className="note-item">إعدادات دبلجة إلى AR / EN / ES في مشروع واحد</div>
                <div className="note-item">خيارات Multi-Speaker وLip Sync وSpeed Mode</div>
              </div>
            </SectionCard>

            <SectionCard title="ما الذي يلزم للتنفيذ الفعلي الكامل؟" subtitle="لتحويل هذه الإعدادات إلى محرك إنتاج سينمائي">
              <div className="notes-list">
                <div className="note-item">WhisperX + Diarization لاكتشاف اللغة وفصل الشخصيات</div>
                <div className="note-item">Translation + TTS + Voice Cloning بإذن قانوني</div>
                <div className="note-item">Lip Sync engine وربط التوقيت مع كل وجه</div>
                <div className="note-item">GPU Workers وQueue للإخراج السريع</div>
              </div>
            </SectionCard>
          </div>
        </div>
      </div>
    </section>
  );
}
