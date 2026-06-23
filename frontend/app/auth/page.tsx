import Link from 'next/link';

import { SectionCard } from '@/components/ui';

export default function AuthPage() {
  return (
    <section className="page-section">
      <div className="container auth-grid">
        <SectionCard title="ادخل إلى مساحة العمل" subtitle="واجهة تسجيل جاهزة للربط مع أي مزود مصادقة">
          <div className="form-grid" style={{ marginTop: 18 }}>
            <label className="field full">
              <span>البريد الإلكتروني</span>
              <input className="input" type="email" placeholder="name@example.com" />
            </label>
            <label className="field full">
              <span>كلمة المرور</span>
              <input className="input" type="password" placeholder="••••••••" />
            </label>
          </div>

          <div className="inline-actions" style={{ marginTop: 18 }}>
            <Link href="/dashboard" className="button primary">
              دخول إلى لوحة التحكم
            </Link>
            <button className="button secondary" type="button">
              الدخول عبر Google
            </button>
          </div>
        </SectionCard>

        <SectionCard title="ماذا بعد تسجيل الدخول؟" subtitle="تجربة الاستخدام المتوقعة للمستخدم النهائي">
          <div className="notes-list">
            <div className="note-item">إنشاء مشروع دبلجة جديد</div>
            <div className="note-item">رفع الفيديو وتحديد اللغة والصوت</div>
            <div className="note-item">متابعة التقدم لحظة بلحظة</div>
            <div className="note-item">تنزيل MP4 وSRT والنص الكامل</div>
          </div>
        </SectionCard>
      </div>
    </section>
  );
}
