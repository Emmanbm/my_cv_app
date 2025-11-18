function addLink() {
  const container = document.getElementById("links");
  if (container) {
    const div = document.createElement("div");
    div.classList.add("link-block");
    div.innerHTML = `
    <input type="text" placeholder="Titre (ex: LinkedIn)" name="link_title">
    <input type="text" placeholder="https://..." name="link_url">`;
    container.appendChild(div);
  }
}

function addSkill(id = "hard-skills", value = "") {
  const container = document.getElementById(id);

  if (container) {
    const values = value.split(",");
    if (!values.some((v) => v.trim())) container.replaceChildren();
    values.forEach((v, index) => {
      const li = document.createElement("li");
      if (!v.trim()) {
        return;
      }
      li.innerHTML = v.trim();
      const children = container.children;
      if (index >= children.length) {
        container.appendChild(li);
      } else {
        container.replaceChild(li, children[index]);
      }
    });
  }
}

document.addEventListener("DOMContentLoaded", () => {
  const btnAddLink = document.getElementById("add-link-btn");
  btnAddLink?.addEventListener("click", addLink);

  const inputHardSkills = document.getElementById("input-hard-skills");
  const inputSoftSkills = document.getElementById("input-soft-skills");
  const inputLanguages = document.getElementById("input-languages");
  const inputInterests = document.getElementById("input-interests");

  inputHardSkills?.addEventListener("input", (e) =>
    addSkill("hard-skills", e.target.value)
  );
  inputSoftSkills?.addEventListener("input", (e) =>
    addSkill("soft-skills", e.target.value)
  );
  inputLanguages?.addEventListener("input", (e) =>
    addSkill("languages", e.target.value)
  );
  inputInterests?.addEventListener("input", (e) =>
    addSkill("interests", e.target.value)
  );
});
