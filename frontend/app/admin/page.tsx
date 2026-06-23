import { MetricCard, SectionCard, StatusBadge } from '@/components/ui';
import { getAdminMetrics, getProjects } from '@/lib/api';

const langMap: Record<string, string> = {
  ar: 'AR',
  en: 'EN',
  es: 'ES',
  auto: 'AUTO',
};

export default async function AdminPage() {
  const [metrics, projects] = await Promise.all([getAdminMetrics(), getProjects()]);

  return (
    <section className="page-section">
      <div className="container">
        <div style={{ marginBottom: 20 }}>
          <div className="badge">لوحة الإدارة</div>
          <h1 className="page-title">متابعة المستخدمين والمشاريع والموارد</h1>
          <p className="lead">هذه الصفحة تمثل بداية لوحة تشغيل يمكن توسيعها إلى مراقبة الطوابير وGPU والفواتير.</p>
        </div>

        <div className="metric-grid" style={{ marginBottom: 20 }}>
          <MetricCard label="إجمالي المستخدمين" value={String(metrics.total_users)} />
          <MetricCard label="المشاريع النشطة" value={String(metrics.active_projects)} />
          <MetricCard label="مكتمل هذا الشهر" value={String(metrics.completed_this_month)} />
          <MetricCard label="استهلاك GPU" value={`${metrics.gpu_usage_percent}%`} />
        </div>

        <div className="admin-grid">
          <SectionCard title="المشاريع الأخيرة" subtitle="قراءة مباشرة من API المشاريع">
            <div className="table-card" style={{ padding: 0, background: 'transparent', boxShadow: 'none', border: 'none' }}>
              <table className="table">
                <thead>
                  <tr>
                    <th>المشروع</th>
                    <th>اللغات</th>
                    <th>المدة</th>
                    <th>الحالة</th>
                  </tr>
                </thead>
                <tbody>
                  {projects.map((project) => (
                    <tr key={project.id}>
                      <td>{project.title}</td>
                      <td>
                        {langMap[project.source_language]} → {langMap[project.target_language]}
                      </td>
                      <td>{project.duration_label}</td>
                      <td>
                        <StatusBadge status={project.status} />
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </SectionCard>

          <SectionCard title="تنبيهات تشغيل" subtitle="أمثلة لأحداث يمكن ربطها بالسجلات لاحقًا">
            <div className="notes-list">
              <div className="note-item">عامل GPU-2 يعمل بشكل طبيعي.</div>
              <div className="note-item">يوجد مشروع طويل قيد المعالجة لأكثر من ساعتين.</div>
              <div className="note-item">يمكن ربط هذه اللوحة لاحقًا بـ Redis وCelery monitoring.</div>
            </div>
          </SectionCard>
        </div>
      </div>
    </section>
  );
}
