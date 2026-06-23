import Link from 'next/link';

import { SectionCard, StatusBadge } from '@/components/ui';
import { getProject } from '@/lib/api';

const langMap: Record<string, string> = {
  ar: 'العربية',
  en: 'English',
  es: 'Español',
  auto: 'تلقائي',
};

export default async function ProcessingPage({ params }: { params: Promise<{ id: string }> }) {
  const { id } = await params;
  const project = await getProject(id);

  return (
    <section className="page-section">
      <div className="container">
        <div style={{ marginBottom: 20 }}>
          <div className="badge">متابعة المعالجة</div>
          <h1 className="page-title">{project.title}</h1>
          <p className="lead">
            {langMap[project.source_language]} ← {langMap[project.target_language]} • {project.duration_label}
          </p>
        </div>

        <div className="dashboard-grid">
          <SectionCard title="الحالة الحالية" subtitle="تقدم المشروع في الوقت الحالي">
            <div className="row-between">
              <strong>نسبة الإنجاز</strong>
              <StatusBadge status={project.status} />
            </div>
            <div className="progress-track">
              <div className="progress-bar" style={{ width: `${project.progress}%` }} />
            </div>
            <div className="row-between" style={{ marginTop: 12 }}>
              <span className="muted">{project.progress}%</span>
              <Link href={`/result/${project.id}`} className="button secondary">
                فتح صفحة النتائج
              </Link>
            </div>

            <div className="timeline" style={{ marginTop: 18 }}>
              {project.steps.map((step) => (
                <div key={step.key} className={`timeline-item ${step.status}`}>
                  <div className="row-between">
                    <strong>{step.label}</strong>
                    <StatusBadge status={step.status} />
                  </div>
                  <p className="muted compact">{step.description}</p>
                </div>
              ))}
            </div>
          </SectionCard>

          <SectionCard title="بيانات المشروع" subtitle="المدخلات والمخرجات المتوقعة">
            <div className="notes-list">
              <div className="note-item">المعرف: {project.id}</div>
              <div className="note-item">الملف: {project.file_name ?? 'لم يتم إرفاق ملف بعد'}</div>
              <div className="note-item">نوع الصوت: {project.voice_type}</div>
              <div className="note-item">المخرجات: {project.outputs.join(', ').toUpperCase()}</div>
            </div>

            {project.notes ? (
              <div className="upload-box" style={{ marginTop: 16 }}>
                <strong>ملاحظات</strong>
                <p className="muted compact">{project.notes}</p>
              </div>
            ) : null}
          </SectionCard>
        </div>
      </div>
    </section>
  );
}
