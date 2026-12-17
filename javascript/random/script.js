const button = document.querySelector("#generate");
const result = document.querySelector("#result");

button.addEventListener("click", () => {
  result.textContent = Math.floor(Math.random() * 100) + 1;
});