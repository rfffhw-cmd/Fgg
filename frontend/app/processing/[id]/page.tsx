import Link from 'next/link';

import { SectionCard, StatusBadge } from '@/components/ui';
import { getProject } from '@/lib/api';

const langMap: Record<string, string> = {
  ar: 'العربية',
  en: 'English',
  es: 'Español',
  auto: 'اكتشاف تلقائي',
};

function formatLanguage(code: string) {
  return langMap[code] ?? code.toUpperCase();
}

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
            {formatLanguage(project.source_language)} ← {project.target_languages.map(formatLanguage).join(' / ')} • {project.duration_label}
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

          <SectionCard title="بيانات المشروع" subtitle="إعدادات الدبلجة الحالية">
            <div className="notes-list">
              <div className="note-item">المعرف: {project.id}</div>
              <div className="note-item">الملف: {project.file_name ?? 'لم يتم إرفاق ملف بعد'}</div>
              <div className="note-item">نوع الصوت الأساسي: {project.voice_type}</div>
              <div className="note-item">اللغات النهائية: {project.target_languages.map(formatLanguage).join(' / ')}</div>
              <div className="note-item">وضع السرعة: {project.speed_mode}</div>
              <div className="note-item">عدد الشخصيات المكتشفة: {project.detected_speakers}</div>
              <div className="note-item">فصل المتحدثين: {project.speaker_separation ? 'مفعل' : 'غير مفعل'}</div>
              <div className="note-item">مزامنة الشفاه: {project.lip_sync ? 'مفعلة' : 'غير مفعلة'}</div>
            </div>

            {project.speaker_profiles.length ? (
              <div className="upload-box" style={{ marginTop: 16 }}>
                <strong>توزيع الأصوات على الشخصيات</strong>
                <div className="notes-list" style={{ marginTop: 12 }}>
                  {project.speaker_profiles.map((profile) => (
                    <div key={profile} className="note-item">
                      {profile}
                    </div>
                  ))}
                </div>
              </div>
            ) : null}

            {project.processing_logs.length ? (
              <div className="upload-box" style={{ marginTop: 16 }}>
                <strong>سجل المحرك</strong>
                <div className="notes-list" style={{ marginTop: 12 }}>
                  {project.processing_logs.map((log) => (
                    <div key={log} className="note-item">
                      {log}
                    </div>
                  ))}
                </div>
              </div>
            ) : null}

            <div className="upload-box" style={{ marginTop: 16 }}>
              <strong>وضع المحرك الحالي</strong>
              <p className="muted compact">
                {project.render_mode === 'self-hosted'
                  ? 'المشروع يعمل على محرك محلي Self-hosted.'
                  : project.render_mode === 'openai-assisted'
                    ? 'المشروع يعمل على مزود ذكاء اصطناعي خارجي.'
                    : 'المشروع يعمل حاليًا في وضع تجريبي/تحليلي، وقد لا ينتج فيديو مدبلج نهائي.'}
              </p>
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
