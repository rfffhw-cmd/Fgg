import Link from 'next/link';

import { MetricCard, SectionCard, StatusBadge } from '@/components/ui';
import { getProjects } from '@/lib/api';

const langMap: Record<string, string> = {
  ar: 'العربية',
  en: 'English',
  es: 'Español',
  auto: 'اكتشاف تلقائي',
};

function formatLanguage(code: string) {
  return langMap[code] ?? code.toUpperCase();
}

export default async function DashboardPage() {
  const projects = await getProjects();

  return (
    <section className="page-section">
      <div className="container">
        <div style={{ marginBottom: 20 }}>
          <div className="badge">لوحة التحكم</div>
          <h1 className="page-title">إدارة مشاريع الدبلجة متعددة اللغات والشخصيات</h1>
          <p className="lead">تعرض اللوحة الآن اللغات المستهدفة، وضع السرعة، وحالة دعم المتحدثين المتعددين لكل مشروع.</p>
        </div>

        <div className="metric-grid" style={{ marginBottom: 20 }}>
          <MetricCard label="إجمالي المشاريع" value={String(projects.length)} />
          <MetricCard label="قيد المعالجة" value={String(projects.filter((p) => p.status === 'processing').length)} />
          <MetricCard label="مكتملة" value={String(projects.filter((p) => p.status === 'completed').length)} />
          <MetricCard label="مشاريع Multi-Speaker" value={String(projects.filter((p) => p.multi_speaker).length)} />
        </div>

        <div className="dashboard-grid">
          <SectionCard title="المشاريع الحالية" subtitle="آخر المشاريع الموجودة في النظام">
            <div className="project-list">
              {projects.map((project) => (
                <div key={project.id} className="project-item">
                  <div className="row-between">
                    <div>
                      <strong>{project.title}</strong>
                      <p className="muted compact">
                        {formatLanguage(project.source_language)} ← {project.target_languages.map(formatLanguage).join(' / ')} • {project.duration_label}
                      </p>
                      <p className="muted compact">
                        {project.multi_speaker ? 'متعدد الشخصيات' : 'متحدث واحد'} • {project.lip_sync ? 'Lip Sync مفعل' : 'بدون Lip Sync'} • سرعة {project.speed_mode}
                      </p>
                    </div>
                    <StatusBadge status={project.status} />
                  </div>

                  <div className="progress-track">
                    <div className="progress-bar" style={{ width: `${project.progress}%` }} />
                  </div>

                  <div className="row-between" style={{ marginTop: 12 }}>
                    <span className="muted">{project.progress}%</span>
                    <div className="inline-actions">
                      <Link href={`/processing/${project.id}`} className="button secondary">
                        متابعة
                      </Link>
                      <Link href={`/result/${project.id}`} className="button ghost">
                        النتائج
                      </Link>
                    </div>
                  </div>
                </div>
              ))}
            </div>
          </SectionCard>

          <SectionCard title="إجراءات سريعة" subtitle="بدء أو متابعة العمل">
            <div className="notes-list">
              <Link href="/upload" className="note-item">
                + إنشاء مشروع جديد
              </Link>
              <Link href="/processing/proj_demo_001" className="note-item">
                متابعة مشروع فيلم متعدد الشخصيات
              </Link>
              <Link href="/result/proj_demo_003" className="note-item">
                فتح نتيجة مكتملة متعددة اللغات
              </Link>
              <Link href="/admin" className="note-item">
                الذهاب إلى لوحة الإدارة
              </Link>
            </div>
          </SectionCard>
        </div>
      </div>
    </section>
  );
}
