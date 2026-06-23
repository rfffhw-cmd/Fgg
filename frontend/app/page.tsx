import Link from 'next/link';

import { MetricCard, SectionCard, StatusBadge } from '@/components/ui';

export default function HomePage() {
  return (
    <>
      <section className="hero-section">
        <div className="container hero-grid">
          <div>
            <div className="badge">منصة دبلجة متعددة اللغات ومتعددة الشخصيات</div>
            <h1 className="hero-title">
              دبلجة <span className="accent">أي فيديو</span> من أي لغة إلى <span className="accent">العربية</span> و<span className="accent">الإنجليزية</span> و<span className="accent">الإسبانية</span>
            </h1>
            <p className="lead">
              يدعم النظام اكتشاف اللغة تلقائيًا، فصل المتحدثين داخل الفيلم أو المشهد، تعيين صوت مستقل لكل شخصية، مزامنة الصوت مع الوجوه، وإخراج سريع بعدة لغات في مشروع واحد.
            </p>

            <div className="hero-actions">
              <Link href="/upload" className="button primary">
                ابدأ دبلجة فيديو الآن
              </Link>
              <Link href="/dashboard" className="button secondary">
                فتح لوحة التحكم
              </Link>
            </div>

            <div className="pill-row" style={{ marginTop: 20 }}>
              <span className="pill">اكتشاف تلقائي لأي لغة</span>
              <span className="pill">دبلجة إلى AR / EN / ES</span>
              <span className="pill">أصوات مختلفة لكل شخصية</span>
            </div>
          </div>

          <div className="card hero-card">
            <div className="row-between">
              <div>
                <span className="eyebrow">مشروع مباشر</span>
                <h3 style={{ margin: '6px 0 0' }}>Epic Movie Trailer</h3>
              </div>
              <StatusBadge status="processing" />
            </div>

            <div className="metric-grid" style={{ marginTop: 18 }}>
              <MetricCard label="مدة الفيديو" value="01:48:39" />
              <MetricCard label="لغة المصدر" value="Auto Detect" />
              <MetricCard label="اللغات المستهدفة" value="AR / EN / ES" />
              <MetricCard label="عدد الشخصيات" value="4 Speakers" />
            </div>

            <div className="stat-box" style={{ marginTop: 16 }}>
              <div className="row-between">
                <strong>نسبة الإنجاز الحالية</strong>
                <strong>72%</strong>
              </div>
              <div className="progress-track">
                <div className="progress-bar" style={{ width: '72%' }} />
              </div>
              <p className="muted compact">تم فصل الشخصيات، والآن يتم إنشاء أصوات مستقلة مع تحضير مزامنة الشفاه والإخراج السريع.</p>
            </div>
          </div>
        </div>
      </section>

      <section className="page-section">
        <div className="container">
          <div style={{ marginBottom: 20 }}>
            <h2 className="section-title">ما الذي يقدمه الموقع الآن؟</h2>
            <p className="muted">واجهة حقيقية + API حقيقي + بنية واضحة لتطوير الدبلجة الفعلية متعددة المتحدثين.</p>
          </div>

          <div className="feature-grid">
            <SectionCard title="أي لغة كمصدر" subtitle="اعتماد الاكتشاف التلقائي">
              <p className="muted compact">بدل تقييد المستخدم بعدة لغات فقط، الواجهة الآن تركز على رفع أي فيديو وترك اكتشاف اللغة تلقائيًا داخل pipeline.</p>
            </SectionCard>
            <SectionCard title="أكثر من شخصية" subtitle="فصل المتحدثين وتخصيص الأصوات">
              <p className="muted compact">تم تجهيز الواجهة والنموذج البياني لاستيعاب أكثر من متحدث داخل الفيلم مع Voice Assignment مستقل لكل شخصية.</p>
            </SectionCard>
            <SectionCard title="مزامنة وإخراج سريع" subtitle="Fast / Balanced / Studio">
              <p className="muted compact">يمكن اختيار نمط السرعة بين إخراج سريع، متوازن، أو ستوديو مع إمكانية إضافة مزامنة الشفاه عند الحاجة.</p>
            </SectionCard>
          </div>
        </div>
      </section>

      <section className="page-section">
        <div className="container">
          <div style={{ marginBottom: 20 }}>
            <h2 className="section-title">كيف نحقق الدبلجة السينمائية؟</h2>
          </div>

          <div className="workflow-grid">
            <div className="workflow-step">
              <strong>1) تحليل أي لغة</strong>
              <p className="muted compact">اكتشاف اللغة تلقائيًا واستخراج النص والتوقيت من أي فيديو.</p>
            </div>
            <div className="workflow-step">
              <strong>2) فصل الشخصيات</strong>
              <p className="muted compact">Diarization لتحديد كل متحدث ومنحه صوتًا مستقلًا.</p>
            </div>
            <div className="workflow-step">
              <strong>3) ترجمة متعددة</strong>
              <p className="muted compact">إنتاج العربية والإنجليزية والإسبانية في مشروع واحد.</p>
            </div>
            <div className="workflow-step">
              <strong>4) مزامنة وإخراج</strong>
              <p className="muted compact">Lip Sync + Rendering سريع للفيديو النهائي بكل لغة.</p>
            </div>
          </div>
        </div>
      </section>

      <div className="footer-space" />
    </>
  );
}
