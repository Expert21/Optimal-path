const rows = 15;
const cols = 20; // 15x20 Grid
let gridValues = [];
let dpValues = [];

document.addEventListener('DOMContentLoaded', () => {
    generateGrid();
    document.getElementById('generateBtn').addEventListener('click', generateGrid);
    document.getElementById('solveBtn').addEventListener('click', solveGrid);
});

function generateGrid() {
    const gridContainer = document.getElementById('gridContainer');
    const statusText = document.getElementById('statusText');

    gridContainer.style.gridTemplateColumns = `repeat(${cols}, 1fr)`;
    gridContainer.innerHTML = '';
    gridValues = [];
    dpValues = []; // Clear previous solutions

    statusText.innerText = "Ready";

    for (let r = 0; r < rows; r++) {
        const rowData = [];
        const dpRow = [];
        for (let c = 0; c < cols; c++) {
            // Random value 1-9
            const val = Math.floor(Math.random() * 9) + 1;
            rowData.push(val);
            dpRow.push(0);

            const cell = document.createElement('div');
            cell.classList.add('cell');
            cell.id = `cell-${r}-${c}`;

            // Internal value (small number)
            const valSpan = document.createElement('span');
            valSpan.classList.add('value');
            valSpan.innerText = val;

            // Center big number (initially just the value, later the cost)
            const costSpan = document.createElement('div');
            costSpan.classList.add('cost');
            // We leave cost empty or showing value depending on taste.
            // Let's hide cost initially, only show value in top right to keep it clean?
            // Actually, let's show value in center until solved.
            costSpan.innerText = "";

            cell.appendChild(valSpan);
            cell.appendChild(costSpan);
            gridContainer.appendChild(cell);
        }
        gridValues.push(rowData);
        dpValues.push(dpRow);
    }
}

function sleep(ms) {
    return new Promise(resolve => setTimeout(resolve, ms));
}

async function solveGrid() {
    const statusText = document.getElementById('statusText');
    statusText.innerText = "Computing DP Table...";

    // Disable buttons
    document.getElementById('generateBtn').disabled = true;
    document.getElementById('solveBtn').disabled = true;

    // 1. Fill DP Table Forward
    for (let r = 0; r < rows; r++) {
        for (let c = 0; c < cols; c++) {
            const cell = document.getElementById(`cell-${r}-${c}`);
            const costSpan = cell.querySelector('.cost');
            const val = gridValues[r][c];

            cell.classList.add('current');

            let minPrev = 0;
            let cameFromTop = false;

            if (r === 0 && c === 0) {
                // Start
                minPrev = 0;
            } else if (r === 0) {
                // Top Row: Can only come from Left
                minPrev = dpValues[r][c - 1];
                highlightCompare(r, c - 1);
            } else if (c === 0) {
                // Left Col: Can only come from Top
                minPrev = dpValues[r - 1][c];
                highlightCompare(r - 1, c);
            } else {
                // Middle: Top or Left?
                const topVal = dpValues[r - 1][c];
                const leftVal = dpValues[r][c - 1];

                highlightCompare(r - 1, c);
                highlightCompare(r, c - 1);

                // Visualization delay for comparison
                await sleep(10); // Slight pause to see comparison

                if (topVal < leftVal) {
                    minPrev = topVal;
                    cameFromTop = true;
                } else {
                    minPrev = leftVal;
                    cameFromTop = false;
                }
            }

            const totalCost = minPrev + val;
            dpValues[r][c] = totalCost;

            // Update UI
            costSpan.innerText = totalCost;

            // Small delay to visualize "writing"
            await sleep(15);

            // Cleanup
            cell.classList.remove('current');
            removeHighlights();
        }
    }

    statusText.innerText = "Backtracking Path...";
    await sleep(500);

    // 2. Backtrack for Path
    let r = rows - 1;
    let c = cols - 1;
    let pathCost = dpValues[r][c];

    while (r >= 0 && c >= 0) {
        const cell = document.getElementById(`cell-${r}-${c}`);
        cell.classList.add('path');

        await sleep(50); // Path animation speed

        if (r === 0 && c === 0) break;

        const currentCost = dpValues[r][c];
        const val = gridValues[r][c];
        const prevCostShouldBe = currentCost - val;

        // Where did we come from?
        // Check Top
        if (r > 0 && dpValues[r - 1][c] === prevCostShouldBe) {
            r--;
        }
        // Check Left
        else if (c > 0 && dpValues[r][c - 1] === prevCostShouldBe) {
            c--;
        } else {
            // Should not happen in simple grid logic unless purely random edge match, 
            // but for simple DP either top or left MUST match.
            // Fallback for edge cases (e.g. first row/col)
            if (r === 0) c--;
            else if (c === 0) r--;
        }
    }

    statusText.innerText = `Optimal Cost: ${pathCost}`;
    document.getElementById('generateBtn').disabled = false;
    document.getElementById('solveBtn').disabled = false;
}

function highlightCompare(r, c) {
    const el = document.getElementById(`cell-${r}-${c}`);
    if (el) el.classList.add('compare');
}

function removeHighlights() {
    const compared = document.querySelectorAll('.compare');
    compared.forEach(el => el.classList.remove('compare'));
}
