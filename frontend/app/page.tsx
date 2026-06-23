import Link from 'next/link';

import { MetricCard, SectionCard, StatusBadge } from '@/components/ui';

export default function HomePage() {
  return (
    <>
      <section className="hero-section">
        <div className="container hero-grid">
          <div>
            <div className="badge">منصة حقيقية قابلة للتطوير والنشر</div>
            <h1 className="hero-title">
              دبلجة الفيديو بالذكاء الاصطناعي إلى <span className="accent">العربية</span> و<span className="accent">الإنجليزية</span> و<span className="accent">الإسبانية</span>
            </h1>
            <p className="lead">
              هذا الإصدار هو بداية موقع حقيقي مبني على Next.js وFastAPI، ومجهّز للتوسع إلى رفع ملفات، طوابير معالجة، ودمج Whisper وTTS وFFmpeg.
            </p>

            <div className="hero-actions">
              <Link href="/upload" className="button primary">
                إنشاء مشروع جديد
              </Link>
              <Link href="/dashboard" className="button secondary">
                فتح لوحة التحكم
              </Link>
            </div>

            <div className="pill-row" style={{ marginTop: 20 }}>
              <span className="pill">Next.js Frontend</span>
              <span className="pill">FastAPI Backend</span>
              <span className="pill">قابل للنشر على Vercel + Render</span>
            </div>
          </div>

          <div className="card hero-card">
            <div className="row-between">
              <div>
                <span className="eyebrow">مشروع مباشر</span>
                <h3 style={{ margin: '6px 0 0' }}>Marketing Campaign Video</h3>
              </div>
              <StatusBadge status="processing" />
            </div>

            <div className="metric-grid" style={{ marginTop: 18 }}>
              <MetricCard label="مدة الفيديو" value="01:48:39" />
              <MetricCard label="لغة المصدر" value="English" />
              <MetricCard label="اللغة المستهدفة" value="العربية" />
              <MetricCard label="المخرجات" value="MP4 + SRT" />
            </div>

            <div className="stat-box" style={{ marginTop: 16 }}>
              <div className="row-between">
                <strong>نسبة الإنجاز الحالية</strong>
                <strong>72%</strong>
              </div>
              <div className="progress-track">
                <div className="progress-bar" style={{ width: '72%' }} />
              </div>
              <p className="muted compact">استخراج النص اكتمل، والآن يتم توليد الصوت العربي وتهيئة الدمج النهائي.</p>
            </div>
          </div>
        </div>
      </section>

      <section className="page-section">
        <div className="container">
          <div style={{ marginBottom: 20 }}>
            <h2 className="section-title">المزايا في النسخة الحالية</h2>
            <p className="muted">واجهة حقيقية + API حقيقي + هيكل جاهز للنقل إلى الإنتاج.</p>
          </div>

          <div className="feature-grid">
            <SectionCard title="واجهة تطبيق حقيقية" subtitle="صفحات App Router جاهزة للتوسعة">
              <p className="muted compact">الرئيسية، تسجيل الدخول، لوحة التحكم، إنشاء مشروع، المتابعة، النتائج، ولوحة الإدارة.</p>
            </SectionCard>
            <SectionCard title="واجهة API جاهزة" subtitle="FastAPI مع endpoints أساسية">
              <p className="muted compact">إنشاء مشروع، جلب المشاريع، جلب تفاصيل مشروع، رفع ملف مبدئي، ومؤشرات الإدارة.</p>
            </SectionCard>
            <SectionCard title="جاهز للربط مع الذكاء الاصطناعي" subtitle="بنية مناسبة للمرحلة القادمة">
              <p className="muted compact">يمكن ربط WhisperX وTTS وFFmpeg وRedis/Celery لاحقًا بدون إعادة بناء الواجهة من الصفر.</p>
            </SectionCard>
          </div>
        </div>
      </section>

      <section className="page-section">
        <div className="container">
          <div style={{ marginBottom: 20 }}>
            <h2 className="section-title">كيف سنتحول إلى منتج كامل؟</h2>
          </div>

          <div className="workflow-grid">
            <div className="workflow-step">
              <strong>1) ربط رفع الملفات</strong>
              <p className="muted compact">S3 أو Cloudflare R2 مع multipart upload.</p>
            </div>
            <div className="workflow-step">
              <strong>2) إنشاء pipeline</strong>
              <p className="muted compact">FFmpeg + WhisperX + Translation + TTS.</p>
            </div>
            <div className="workflow-step">
              <strong>3) إضافة queue</strong>
              <p className="muted compact">Redis + Celery لمعالجة الفيديوهات الطويلة.</p>
            </div>
            <div className="workflow-step">
              <strong>4) نشر عام</strong>
              <p className="muted compact">Frontend على Vercel وBackend على Render أو Fly.io.</p>
            </div>
          </div>
        </div>
      </section>

      <div className="footer-space" />
    </>
  );
}
