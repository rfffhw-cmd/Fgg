import { findMockProject, mockAdminMetrics, mockProjects } from './mock-data';
import type { AdminMetrics, ProjectDetail, ProjectSummary } from './types';

const SERVER_API_URL = process.env.API_URL ?? process.env.NEXT_PUBLIC_API_URL ?? 'http://localhost:8000';
const PUBLIC_API_URL = process.env.NEXT_PUBLIC_API_URL ?? 'http://localhost:8000';

async function safeFetch<T>(path: string, fallback: T): Promise<T> {
  try {
    const response = await fetch(`${SERVER_API_URL}${path}`, {
      cache: 'no-store',
    });

    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    return (await response.json()) as T;
  } catch {
    return fallback;
  }
}

export function getApiUrl(): string {
  return PUBLIC_API_URL;
}

export async function getProjects(): Promise<ProjectSummary[]> {
  return safeFetch<ProjectSummary[]>('/projects', mockProjects);
}

export async function getProject(projectId: string): Promise<ProjectDetail> {
  return safeFetch<ProjectDetail>(`/projects/${projectId}`, findMockProject(projectId));
}

export async function getAdminMetrics(): Promise<AdminMetrics> {
  return safeFetch<AdminMetrics>('/admin/metrics', mockAdminMetrics);
}
