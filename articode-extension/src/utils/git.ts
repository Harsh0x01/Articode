import simpleGit from "simple-git";

export async function getRecentCommits(
  repoPath: string,
  count = 20,
): Promise<string[]> {
  const git = simpleGit(repoPath);
  const log = await git.log({ maxCount: count });
  return log.all.map((c) => c.message);
}

export async function getConventionalCommits(
  repoPath: string,
  fromTag?: string,
  toTag?: string,
): Promise<{ type: string; message: string; hash: string }[]> {
  const git = simpleGit(repoPath);
  const range = fromTag ? `${fromTag}..${toTag || "HEAD"}` : undefined;
  const log = await git.log({ range, format: { hash: "%H", message: "%s" } });
  return log.all
    .map((c) => {
      const match = c.message.match(/^(feat|fix|docs|chore|refactor|test|style|perf)(\(.+\))?!?:\s(.+)/);
      return match
        ? { type: match[1], message: match[3], hash: c.hash }
        : { type: "other", message: c.message, hash: c.hash };
    })
    .filter((c) => c.type !== "other");
}
