export type LanguageCode = 'auto' | 'ar' | 'en' | 'es';
export type ProjectStatus = 'queued' | 'processing' | 'review' | 'completed';
export type StepStatus = 'pending' | 'processing' | 'done';

export interface ProjectSummary {
  id: string;
  title: string;
  source_language: LanguageCode;
  target_language: 'ar' | 'en' | 'es';
  voice_type: string;
  status: ProjectStatus;
  progress: number;
  duration_label: string;
  created_at: string;
}

export interface ProcessingStep {
  key: string;
  label: string;
  status: StepStatus;
  description: string;
}

export interface ProjectDetail extends ProjectSummary {
  notes?: string | null;
  outputs: string[];
  steps: ProcessingStep[];
  file_name?: string | null;
  file_url?: string | null;
}

export interface AdminMetrics {
  total_users: number;
  active_projects: number;
  completed_this_month: number;
  gpu_usage_percent: number;
}
