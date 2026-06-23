import Link from 'next/link';

const links = [
  { href: '/', label: 'الرئيسية' },
  { href: '/dashboard', label: 'لوحة التحكم' },
  { href: '/upload', label: 'رفع فيديو' },
  { href: '/admin', label: 'الإدارة' },
];

export function SiteHeader() {
  return (
    <header className="site-header">
      <div className="container nav-row">
        <Link href="/" className="brand">
          <span className="brand-mark">D</span>
          <span>DubAI</span>
        </Link>

        <nav className="nav-links">
          {links.map((link) => (
            <Link key={link.href} href={link.href}>
              {link.label}
            </Link>
          ))}
        </nav>

        <div className="nav-actions">
          <Link className="button ghost" href="/auth">
            تسجيل الدخول
          </Link>
          <Link className="button primary" href="/upload">
            ابدأ الآن
          </Link>
        </div>
      </div>
    </header>
  );
}
