async function addSkill(type, userId) {
  const input = document.getElementById(`${type}-input`);
  if (input) {
    const skill = input.value.trim();
    if (!skill) return;
    await fetch(`/users/${userId}/${type}/skills/add`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ skill }),
    });
    location.reload();
  }
}
async function deleteSkill(skill, type, userId) {
  console.log({ skill });

  await fetch(`/users/${userId}/${type}/skills/delete`, {
    method: "DELETE",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ skill }),
  });
  location.reload();
}

async function addLanguage(userId) {
  const name = document.getElementById("lang-name")?.value.trim();
  const level = document.getElementById("lang-level")?.value;

  if (!name) return;

  await fetch(`/users/${userId}/languages/add`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ name, level }),
  });
  location.reload();
}
async function deleteLanguage(name, userId) {
  await fetch(`/users/${userId}/languages/delete`, {
    method: "DELETE",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ name }),
  });
  location.reload();
}
