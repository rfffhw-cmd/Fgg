export type LanguageCode = string;
export type TargetLanguage = 'ar' | 'en' | 'es';
export type ProjectStatus = 'queued' | 'processing' | 'review' | 'completed';
export type StepStatus = 'pending' | 'processing' | 'done';
export type SpeedMode = 'fast' | 'balanced' | 'studio';

export interface ProjectSummary {
  id: string;
  title: string;
  source_language: LanguageCode;
  target_language: TargetLanguage;
  target_languages: TargetLanguage[];
  voice_type: string;
  multi_speaker: boolean;
  lip_sync: boolean;
  speed_mode: SpeedMode;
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
  speaker_separation: boolean;
  detected_speakers: number;
  speaker_profiles: string[];
  processing_logs: string[];
  output_assets: { label: string; kind: string; url: string }[];
  transcript_preview?: string | null;
  render_mode: string;
}

export interface AdminMetrics {
  total_users: number;
  active_projects: number;
  completed_this_month: number;
  gpu_usage_percent: number;
}
