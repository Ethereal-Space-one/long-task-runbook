import { fileURLToPath } from 'node:url';
import { FileSystemSkillProvider } from '@deepseek-ai/dsh-skill-filesystem';

export const name = 'long-task-runbook-dsh';
export const inject = ['skills'];

const packagedSkills = fileURLToPath(new URL('../skills/', import.meta.url));

export function apply(ctx) {
  // Package roots have lower precedence than a user's or project's own skill.
  // Do not scan those roots a second time, or copy files into them.
  ctx.skills.registerProvider((control) => new FileSystemSkillProvider(ctx, control, {
    providerName: name,
    includeDefaultRoots: false,
    bundledSkillDir: packagedSkills,
    watch: false,
  }));
}
