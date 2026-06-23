import type { AdminMetrics, ProjectDetail, ProjectSummary } from './types';

export const mockProjects: ProjectSummary[] = [
  {
    id: 'proj_demo_001',
    title: 'Marketing Campaign Video',
    source_language: 'en',
    target_language: 'ar',
    voice_type: 'natural_female',
    status: 'processing',
    progress: 72,
    duration_label: '01:48:39',
    created_at: '2026-06-22T12:00:00Z',
  },
  {
    id: 'proj_demo_002',
    title: 'Corporate Training',
    source_language: 'ar',
    target_language: 'en',
    voice_type: 'natural_male',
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
    voice_type: 'marketing_voice',
    status: 'completed',
    progress: 100,
    duration_label: '00:37:45',
    created_at: '2026-06-20T10:15:00Z',
  },
];

export const mockProjectDetails: ProjectDetail[] = [
  {
    ...mockProjects[0],
    notes: 'احتفظ بالموسيقى الخلفية واجعل النبرة إعلانية وواضحة.',
    outputs: ['mp4', 'srt', 'txt'],
    file_name: 'marketing-campaign.mp4',
    steps: [
      { key: 'upload', label: 'رفع الملف والتحقق', status: 'done', description: 'تم حفظ الملف والتحقق من الصيغة والحجم.' },
      { key: 'transcription', label: 'استخراج النص والتوقيت', status: 'done', description: 'تم اكتشاف اللغة والمتحدثين والتوقيت.' },
      { key: 'translation', label: 'الترجمة وتوليد الأصوات', status: 'processing', description: 'يجري الآن توليد الدبلجة العربية.' },
      { key: 'render', label: 'الدمج والإخراج النهائي', status: 'pending', description: 'سيبدأ بعد اكتمال المقاطع الصوتية.' },
    ],
  },
  {
    ...mockProjects[1],
    notes: 'التركيز على الوضوح التعليمي وتقليل السرعة قليلًا.',
    outputs: ['mp4', 'srt', 'txt', 'mp3'],
    file_name: 'corporate-training.mov',
    file_url: null,
    steps: [
      { key: 'upload', label: 'رفع الملف والتحقق', status: 'done', description: 'تم رفع الملف بنجاح.' },
      { key: 'transcription', label: 'استخراج النص والتوقيت', status: 'done', description: 'تمت كتابة النص الأصلي بدقة.' },
      { key: 'translation', label: 'الترجمة وتوليد الأصوات', status: 'done', description: 'تم إنشاء الصوت الإنجليزي.' },
      { key: 'render', label: 'الدمج والإخراج النهائي', status: 'processing', description: 'الملفات النهائية قيد المراجعة.' },
    ],
  },
  {
    ...mockProjects[2],
    notes: 'نسخة موجهة للسوق الأمريكي.',
    outputs: ['mp4', 'srt', 'txt', 'mp3'],
    file_name: 'latam-product-demo.mkv',
    steps: [
      { key: 'upload', label: 'رفع الملف والتحقق', status: 'done', description: 'اكتمل.' },
      { key: 'transcription', label: 'استخراج النص والتوقيت', status: 'done', description: 'اكتمل.' },
      { key: 'translation', label: 'الترجمة وتوليد الأصوات', status: 'done', description: 'اكتمل.' },
      { key: 'render', label: 'الدمج والإخراج النهائي', status: 'done', description: 'تم التصدير النهائي.' },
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
