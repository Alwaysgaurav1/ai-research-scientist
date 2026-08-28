import { api } from '@/lib/api';
import { describe, it, expect, vi } from 'vitest';

global.fetch = vi.fn();

describe('API Client', () => {
  it('should list projects', async () => {
    const mockResponse = { items: [], total: 0, page: 1, page_size: 20, total_pages: 0 };
    (fetch as any).mockResolvedValueOnce({
      ok: true,
      json: async () => mockResponse,
    });

    const res = await api.listProjects();
    expect(res).toEqual(mockResponse);
  });
});