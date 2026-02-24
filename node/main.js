const fs = require("fs");

const ITERATIONS = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 200, 300, 400, 500, 600, 700, 800, 900, 1000, 1200, 1400, 1600, 1800, 2000, 2200, 2400, 2600, 2800, 3000, 3250, 3500, 3750, 4000, 4250, 4500, 4750, 5000];

function rand() {
    return Math.floor(Math.random() * 100) + 1;
}

function sleep(ms) {
    return new Promise(resolve => setTimeout(resolve, ms));
}

async function benchmark(name, func) {
    const start = Date.now();
    await func();
    const end = Date.now();
    console.log(`${name}: ${end - start} ms`);
}

(async () => {
    for (let n of ITERATIONS) {
        console.log(`\n--- Node | Iterações: ${n} ---`);

        await benchmark("Loop 1 - Soma", async () => {
            let total = 0;
            for (let i = 0; i < n; i++) {
                total += rand() + rand();
            }
        });

        await benchmark("Loop 2 - Log arquivo", async () => {
            let stream = fs.createWriteStream("node_log.txt", { flags: "a" });
            for (let i = 0; i < n; i++) {
                stream.write((rand() + rand()) + "\n");
            }
            stream.end();
        });

        await benchmark("Loop 3 - Delay", async () => {
            let total = 0;
            for (let i = 0; i < n; i++) {
                total += rand() + rand();
                await sleep(Math.random() * 80 + 20);
            }
        });
    }
})();