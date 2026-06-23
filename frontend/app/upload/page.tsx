import { ProjectForm } from '@/components/project-form';
import { SectionCard } from '@/components/ui';

export default function UploadPage() {
  return (
    <section className="page-section">
      <div className="container">
        <div style={{ marginBottom: 20 }}>
          <div className="badge">إنشاء مشروع</div>
          <h1 className="page-title">أدخل إعدادات الدبلجة وابدأ التنفيذ</h1>
          <p className="lead">في هذه المرحلة تم ربط إنشاء المشروع فعليًا مع الـ API، ويمكن أيضًا رفع ملف فيديو إلى الخادم المحلي. الخطوة القادمة ستكون النقل إلى تخزين سحابي ورفع متعدد الأجزاء.</p>
        </div>

        <div className="upload-grid">
          <SectionCard title="بيانات المشروع" subtitle="هذه الاستمارة ترسل طلب إنشاء مشروع إلى FastAPI">
            <ProjectForm />
          </SectionCard>

          <div className="side-stack">
            <SectionCard title="ما هو الجاهز الآن؟" subtitle="موجود فعليًا داخل الكود">
              <div className="notes-list">
                <div className="note-item">واجهة Next.js متعددة الصفحات</div>
                <div className="note-item">API لإنشاء وعرض المشاريع</div>
                <div className="note-item">Endpoint مبدئي لرفع ملف داخل المشروع</div>
                <div className="note-item">Docker Compose للتشغيل المحلي</div>
              </div>
            </SectionCard>

            <SectionCard title="المرحلة القادمة" subtitle="لتحويله إلى منصة إنتاج فعلية">
              <div className="notes-list">
                <div className="note-item">ربط التخزين السحابي للملفات الكبيرة</div>
                <div className="note-item">Queue لمعالجة الفيديوهات الطويلة</div>
                <div className="note-item">دمج WhisperX والترجمة وTTS</div>
                <div className="note-item">نظام مستخدمين واشتراكات وفواتير</div>
              </div>
            </SectionCard>
          </div>
        </div>
      </div>
    </section>
  );
}
