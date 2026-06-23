import type { ReactNode } from 'react';

export function SectionCard({ title, subtitle, children }: { title: string; subtitle?: string; children: ReactNode }) {
  return (
    <section className="card section-card">
      <div className="section-card-head">
        <div>
          <h3>{title}</h3>
          {subtitle ? <p className="muted compact">{subtitle}</p> : null}
        </div>
      </div>
      {children}
    </section>
  );
}

export function MetricCard({ label, value, hint }: { label: string; value: string; hint?: string }) {
  return (
    <div className="card metric-card">
      <span className="eyebrow">{label}</span>
      <strong>{value}</strong>
      {hint ? <p className="muted compact">{hint}</p> : null}
    </div>
  );
}

export function StatusBadge({ status }: { status: string }) {
  const labelMap: Record<string, string> = {
    queued: 'في الانتظار',
    processing: 'قيد المعالجة',
    review: 'مراجعة',
    completed: 'مكتمل',
    pending: 'انتظار',
    done: 'تم',
  };

  return <span className={`status status-${status}`}>{labelMap[status] ?? status}</span>;
}
