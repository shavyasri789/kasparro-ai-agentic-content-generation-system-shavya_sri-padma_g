async function viewPage(type) {
    const viewer = document.getElementById('content-viewer');
    const title = document.getElementById('viewer-title');
    const body = document.getElementById('viewer-body');

    viewer.classList.remove('hidden');
    body.innerHTML = '<div style="text-align:center; padding: 2rem;">Loading...</div>';

    try {
        let url = '';
        if (type === 'product') url = '../output/product_page.json';
        else if (type === 'faq') url = '../output/faq.json';
        else if (type === 'comparison') url = '../output/comparison_page.json';

        const response = await fetch(url);
        if (!response.ok) throw new Error('File not found. Make sure output exists.');
        const data = await response.json();

        if (type === 'product') renderProduct(data, title, body);
        else if (type === 'faq') renderFAQ(data, title, body);
        else if (type === 'comparison') renderComparison(data, title, body);

    } catch (e) {
        body.innerHTML = `<div style="color: #ff6b6b; text-align: center;">Error: ${e.message}<br>Make sure main.py has been run.</div>`;
    }
}

function closeViewer() {
    document.getElementById('content-viewer').classList.add('hidden');
}

function renderProduct(data, titleEl, bodyEl) {
    titleEl.textContent = "Product Page";
    bodyEl.innerHTML = `
        <div class="section">
            <h1>${data.header.product_name}</h1>
            <p>${data.header.tagline}</p>
            <div class="price-tag">${data.details.price}</div>
        </div>

        <div class="section">
            <h3>Details</h3>
            <p><strong>Skin Type:</strong> ${data.details.available_skin_types}</p>
            <p><strong>Ingredients:</strong> ${data.details.ingredients_list}</p>
        </div>

        <div class="section">
            <h3>Benefits</h3>
            <div class="tag-cloud">
                ${data.benefits_section.items.map(i => `<span class="tag">${i}</span>`).join('')}
            </div>
        </div>

        <div class="section">
            <h3>Usage</h3>
            <p>${data.usage_section.instructions}</p>
            <small><em>Tip: ${data.usage_section.tip}</em></small>
        </div>

        <div class="section" style="border-color: #ff6b6b;">
            <h3 style="color: #ff6b6b;">Safety Info</h3>
            <p>${data.safety_info}</p>
        </div>
    `;
}

function renderFAQ(data, titleEl, bodyEl) {
    titleEl.textContent = "FAQ Page";
    bodyEl.innerHTML = `
        <div class="section">
            <h1>${data.title}</h1>
            ${data.faqs.map(item => `
                <div class="faq-item">
                    <div class="faq-q">${item.q}</div>
                    <div class="faq-a">${item.a}</div>
                    <div style="font-size:0.8rem; color:#8b949e; margin-top:0.3rem;">Category: ${item.category}</div>
                </div>
            `).join('')}
        </div>
    `;
}

function renderComparison(data, titleEl, bodyEl) {
    titleEl.textContent = "Comparison Page";
    bodyEl.innerHTML = `
        <div class="section">
            <h1>Product Comparison</h1>
            <p>${data.summary}</p>
        </div>

         <div class="section">
            <h3>Verdict</h3>
             <ul style="line-height: 1.6;">
                <li><strong>Price:</strong> ${data.comparison_table.price_comparison}</li>
                <li><strong>Ingredients:</strong> ${data.comparison_table.ingredient_comparison}</li>
                <li><strong>Suitability:</strong> ${data.comparison_table.suitability_comparison}</li>
             </ul>
        </div>

        <div class="section">
            <h3>Data Table</h3>
            <table class="comparison-table">
                <thead>
                    <tr>
                        <th>Feature</th>
                        <th>${data.products[0].product_name || data.products[0].name}</th>
                        <th>${data.products[1].name}</th>
                    </tr>
                </thead>
                <tbody>
                    <tr>
                        <td>Price</td>
                        <td>${data.products[0].price}</td>
                        <td>${data.products[1].price}</td>
                    </tr>
                    <tr>
                         <td>Concentration</td>
                        <td>${data.products[0].concentration}</td>
                        <td>${data.products[1].concentration}</td>
                    </tr>
                     <tr>
                         <td>Validation</td>
                        <td>✅ Agent Verified</td>
                        <td>-</td>
                    </tr>
                </tbody>
            </table>
        </div>
    `;
}
