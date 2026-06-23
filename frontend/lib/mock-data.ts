import type { AdminMetrics, ProjectDetail, ProjectSummary } from './types';

export const mockProjects: ProjectSummary[] = [
  {
    id: 'proj_demo_001',
    title: 'Epic Movie Trailer',
    source_language: 'auto',
    target_language: 'ar',
    target_languages: ['ar', 'en', 'es'],
    voice_type: 'cinematic_multi_cast',
    multi_speaker: true,
    lip_sync: true,
    speed_mode: 'balanced',
    status: 'processing',
    progress: 72,
    duration_label: '01:48:39',
    created_at: '2026-06-22T12:00:00Z',
  },
  {
    id: 'proj_demo_002',
    title: 'Corporate Training Global',
    source_language: 'ar',
    target_language: 'en',
    target_languages: ['en', 'es'],
    voice_type: 'natural_male',
    multi_speaker: false,
    lip_sync: false,
    speed_mode: 'fast',
    status: 'review',
    progress: 93,
    duration_label: '02:14:11',
    created_at: '2026-06-21T16:20:00Z',
  },
  {
    id: 'proj_demo_003',
    title: 'Product Demo LATAM',
    source_language: 'es',
    target_language: 'en',
    target_languages: ['en', 'ar'],
    voice_type: 'marketing_voice',
    multi_speaker: true,
    lip_sync: true,
    speed_mode: 'studio',
    status: 'completed',
    progress: 100,
    duration_label: '00:37:45',
    created_at: '2026-06-20T10:15:00Z',
  },
];

export const mockProjectDetails: ProjectDetail[] = [
  {
    ...mockProjects[0],
    notes: 'اكتشاف تلقائي لأي لغة مع فصل المتحدثين ومزامنة كل شخصية بصوت مستقل وإخراج سريع.',
    outputs: ['MP4 لكل لغة', 'SRT متعدد اللغات', 'TXT النص الكامل'],
    file_name: 'epic-movie-trailer.mp4',
    file_url: null,
    speaker_separation: true,
    detected_speakers: 4,
    speaker_profiles: [
      'الشخصية 1 → صوت عربي رجالي عميق',
      'الشخصية 2 → صوت عربي نسائي درامي',
      'الشخصية 3 → صوت إنجليزي شبابي',
      'الشخصية 4 → صوت إسباني قوي',
    ],
    steps: [
      { key: 'upload', label: 'رفع الملف والتحقق', status: 'done', description: 'تم حفظ الفيلم والتحقق من الصيغة والحجم.' },
      { key: 'diarization', label: 'اكتشاف اللغة وفصل المتحدثين', status: 'done', description: 'تم تحليل اللغة وفصل 4 شخصيات مع توقيت مستقل.' },
      { key: 'translation', label: 'الترجمة وتخصيص الأصوات', status: 'processing', description: 'يجري الآن إنشاء أصوات مخصصة للعربية والإنجليزية والإسبانية.' },
      { key: 'render', label: 'مزامنة الشفاه والإخراج السريع', status: 'pending', description: 'سيبدأ الدمج النهائي بعد اكتمال جميع المسارات الصوتية.' },
    ],
  },
  {
    ...mockProjects[1],
    notes: 'نسخة تدريبية سريعة بإخراج إنجليزي وإسباني بدون مزامنة شفاه كاملة.',
    outputs: ['MP4 لكل لغة', 'SRT', 'MP3'],
    file_name: 'corporate-training.mov',
    file_url: null,
    speaker_separation: false,
    detected_speakers: 1,
    speaker_profiles: ['المتحدث الرئيسي → صوت إنجليزي تدريبي واضح'],
    steps: [
      { key: 'upload', label: 'رفع الملف والتحقق', status: 'done', description: 'تم رفع الملف بنجاح.' },
      { key: 'diarization', label: 'اكتشاف اللغة وفصل المتحدثين', status: 'done', description: 'تمت كتابة النص الأصلي وتأكيد وجود متحدث واحد.' },
      { key: 'translation', label: 'الترجمة وتخصيص الأصوات', status: 'done', description: 'تم إنشاء المسارات الإنجليزية والإسبانية.' },
      { key: 'render', label: 'مزامنة الشفاه والإخراج السريع', status: 'processing', description: 'يتم الآن تجهيز النسخ النهائية السريعة.' },
    ],
  },
  {
    ...mockProjects[2],
    notes: 'نسخة موجهة لسوقين مختلفين مع الحفاظ على اختلاف الأصوات بين الشخصيات.',
    outputs: ['MP4 لكل لغة', 'SRT', 'TXT', 'MP3'],
    file_name: 'latam-product-demo.mkv',
    file_url: null,
    speaker_separation: true,
    detected_speakers: 2,
    speaker_profiles: ['المقدمة → صوت إنجليزي تسويقي', 'الضيف → صوت عربي احترافي'],
    steps: [
      { key: 'upload', label: 'رفع الملف والتحقق', status: 'done', description: 'اكتمل.' },
      { key: 'diarization', label: 'اكتشاف اللغة وفصل المتحدثين', status: 'done', description: 'اكتمل.' },
      { key: 'translation', label: 'الترجمة وتخصيص الأصوات', status: 'done', description: 'اكتمل.' },
      { key: 'render', label: 'مزامنة الشفاه والإخراج السريع', status: 'done', description: 'تم التصدير النهائي.' },
    ],
  },
];

export const mockAdminMetrics: AdminMetrics = {
  total_users: 1284,
  active_projects: 24,
  completed_this_month: 312,
  gpu_usage_percent: 78,
};

export function findMockProject(id: string): ProjectDetail {
  return mockProjectDetails.find((item) => item.id === id) ?? mockProjectDetails[0];
}
