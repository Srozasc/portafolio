import { describe, expect, it } from 'vitest';
import { buildCatalog } from '../src/components/Biblioteca3D/catalog';
import type { ProjectEntry } from '../src/components/Biblioteca3D/types';

function makeProject(overrides: Partial<ProjectEntry> = {}): ProjectEntry {
  return {
    slug: 'proj-portafolio-rag',
    title_es: 'Portafolio RAG',
    title_en: 'Portfolio RAG',
    summary_es: 'Portafolio navegable por chatbot. Con arquitectura en AWS.',
    summary_en: 'Chatbot-navigable portfolio. With AWS architecture.',
    year: 2025,
    role_es: 'Tech Lead',
    role_en: 'Tech Lead',
    client: null,
    tags: ['python', 'aws'],
    stack_es: ['Python 3.11 + FastAPI'],
    stack_en: ['Python 3.11 + FastAPI'],
    impact_es: null,
    impact_en: null,
    links: {
      repo: 'https://github.com/Srozasc/portafolio',
      demo: null,
      case_study: null,
    },
    ...overrides,
  };
}

describe('buildCatalog', () => {
  it('links each book to its internal project detail page with ?from=biblioteca, never GitHub', () => {
    const catalog = buildCatalog([makeProject()]);
    expect(catalog).toHaveLength(1);
    expect(catalog[0].link).toBe('/proyectos/proj-portafolio-rag/index.html?from=biblioteca');
  });

  it('preserves project tags so Biblioteca 3D chip queries like ci-cd match', () => {
    const catalog = buildCatalog([
      makeProject({
        slug: 'proj-flashdrop',
        tags: ['microservices', 'ci-cd', 'docker'],
      }),
    ]);
    expect(catalog[0].tags).toEqual(['microservices', 'ci-cd', 'docker']);
  });
});
