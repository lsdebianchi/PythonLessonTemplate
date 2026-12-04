// 1.
{
  const TOTAL = 10_000;
  const start = performance.now();

  for (let i = 0; i < TOTAL; i++) {
    console.log(i);
  }

  const elapsed = (performance.now() - start) / 1000;
  console.log(`Printed ${TOTAL.toLocaleString()} numbers in ${elapsed.toFixed(3)} seconds`);
}

// 2.
{
  const DURATION = 5;
  let n = 0;
  const end = performance.now() + DURATION * 1000;

  while (performance.now() < end) {
    n++;
  }

  console.log(`JavaScript counted to ${n.toLocaleString()} in ${DURATION} seconds`);
}
