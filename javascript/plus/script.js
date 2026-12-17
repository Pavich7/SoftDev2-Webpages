const form = document.querySelector("#addition-form");
const numberA = document.querySelector("#number-a");
const numberB = document.querySelector("#number-b");
const result = document.querySelector("#result");

form.addEventListener("submit", (event) => {
  event.preventDefault();

  const a = Number(numberA.value);
  const b = Number(numberB.value);

  if (Number.isNaN(a) || Number.isNaN(b)) {
    result.textContent = "Please enter valid numbers.";
    return;
  }

  const sum = a + b;
  result.textContent = `Sum: ${sum}`;
});