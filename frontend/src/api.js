export async function getFollowing() {
  const res = await fetch("/api/following");
  if (!res.ok) throw new Error("Failed to fetch");
  return res.json();
}

export async function getFollowerCount(userId) {
  const res = await fetch(`/api/followers/count/${userId}`);
  if (!res.ok) throw new Error("Failed to fetch");
  return res.json();
}