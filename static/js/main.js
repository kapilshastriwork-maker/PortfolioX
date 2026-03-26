document.addEventListener('DOMContentLoaded', function() {
    const dropzone = document.getElementById('dropzone');
    const fileInput = document.getElementById('fileInput');
    const fileInfo = document.getElementById('fileInfo');
    const fileName = document.getElementById('fileName');
    const analyzeBtn = document.getElementById('analyzeBtn');
    const statusArea = document.getElementById('statusArea');
    const statusText = document.getElementById('statusText');
    const spinner = document.getElementById('spinner');
    const resultsSection = document.getElementById('resultsSection');
    const dashboard = document.getElementById('dashboard');
    const resultsPlaceholder = document.getElementById('resultsPlaceholder');

    let selectedFile = null;
    let allocationChart = null;
    let xirrChart = null;

    dropzone.addEventListener('click', () => fileInput.click());

    dropzone.addEventListener('dragover', (e) => {
        e.preventDefault();
        dropzone.classList.add('dragover');
    });

    dropzone.addEventListener('dragleave', () => {
        dropzone.classList.remove('dragover');
    });

    dropzone.addEventListener('drop', (e) => {
        e.preventDefault();
        dropzone.classList.remove('dragover');
        const files = e.dataTransfer.files;
        if (files.length > 0) {
            handleFile(files[0]);
        }
    });

    fileInput.addEventListener('change', (e) => {
        if (e.target.files.length > 0) {
            handleFile(e.target.files[0]);
        }
    });

    function handleFile(file) {
        if (file.type !== 'application/pdf') {
            showStatus('Please select a PDF file', 'error');
            return;
        }

        selectedFile = file;
        fileName.textContent = file.name;
        fileInfo.style.display = 'flex';
        analyzeBtn.disabled = false;
        showStatus('', '');
        resultsSection.style.display = 'none';
        dashboard.style.display = 'none';
    }

    analyzeBtn.addEventListener('click', async () => {
        if (!selectedFile) return;

        showLoading(true);
        showStatus('Uploading your file...', '');

        const formData = new FormData();
        formData.append('file', selectedFile);

        try {
            const response = await fetch('/upload', {
                method: 'POST',
                body: formData
            });

            const data = await response.json();

            if (data.status === 'success') {
                showLoading(false);
                showStatus('File uploaded successfully! Running analysis...', 'success');
                resultsSection.style.display = 'block';
                resultsPlaceholder.style.display = 'none';
                dashboard.style.display = 'block';
                
                populateDashboard(data.data, data.ai_analysis);
            } else {
                showLoading(false);
                showStatus(data.message || 'Upload failed. Please try again.', 'error');
            }
        } catch (error) {
            showLoading(false);
            showStatus('An error occurred. Please check your connection and try again.', 'error');
        }
    });

    function populateDashboard(portfolioData, aiAnalysis) {
        // Section 1: Investor Header
        document.getElementById('investorName').textContent = portfolioData.investor_name || 'Unknown Investor';
        
        const pan = portfolioData.pan || '';
        document.getElementById('investorPan').textContent = pan.length >= 4 ? 'XXXX' + pan.slice(-4) : pan;
        document.getElementById('analysisDate').textContent = portfolioData.analysis_date || '';
        
        // Health Score
        const healthScore = aiAnalysis.health_score || 0;
        const healthLabel = aiAnalysis.overall_health || 'Average';
        const healthGauge = document.getElementById('healthGauge');
        const healthLabelEl = document.getElementById('healthLabel');
        
        healthGauge.classList.remove('good', 'average', 'poor');
        healthLabelEl.classList.remove('good', 'average', 'poor');
        
        if (healthScore > 75) {
            healthGauge.classList.add('good');
            healthGauge.style.background = `conic-gradient(var(--success-color) ${healthScore * 3.6}deg, var(--bg-tertiary) 0deg)`;
            healthLabelEl.classList.add('good');
        } else if (healthScore >= 50) {
            healthGauge.classList.add('average');
            healthGauge.style.background = `conic-gradient(var(--orange-color) ${healthScore * 3.6}deg, var(--bg-tertiary) 0deg)`;
            healthLabelEl.classList.add('average');
        } else {
            healthGauge.classList.add('poor');
            healthGauge.style.background = `conic-gradient(var(--error-color) ${healthScore * 3.6}deg, var(--bg-tertiary) 0deg)`;
            healthLabelEl.classList.add('poor');
        }
        
        document.getElementById('healthScoreValue').textContent = healthScore;
        healthLabelEl.textContent = healthLabel;

        // Section 2: Stats Cards
        const summary = portfolioData.portfolio_summary || {};
        const totalInvested = summary.total_invested || 0;
        const totalValue = summary.total_current_value || 0;
        const overallReturn = summary.overall_absolute_return_pct || 0;
        const totalFunds = summary.total_funds || 0;
        
        document.getElementById('totalInvested').textContent = '₹' + totalInvested.toLocaleString('en-IN', { maximumFractionDigits: 0 });
        document.getElementById('currentValue').textContent = '₹' + totalValue.toLocaleString('en-IN', { maximumFractionDigits: 0 });
        
        const returnEl = document.getElementById('overallReturn');
        const returnArrow = overallReturn >= 0 ? '▲' : '▼';
        returnEl.textContent = returnArrow + ' ' + Math.abs(overallReturn).toFixed(2) + '%';
        returnEl.className = 'stat-value ' + (overallReturn >= 0 ? 'return-positive' : 'return-negative');
        
        document.getElementById('totalFunds').textContent = totalFunds;

        // Section 3: AI Summary
        document.getElementById('aiSummary').textContent = aiAnalysis.summary || 'No summary available';
        document.getElementById('aiRecommendation').textContent = aiAnalysis.top_recommendation || 'No recommendations';

        // Section 4: Fund Table
        const fundsTableBody = document.getElementById('fundsTableBody');
        fundsTableBody.innerHTML = '';
        
        const fundInsights = aiAnalysis.fund_insights || [];
        
        portfolioData.funds.forEach(fund => {
            const insight = fundInsights.find(i => i.fund_name === fund.fund_name) || {};
            const rating = insight.rating || 'Average';
            
            const row = document.createElement('tr');
            
            const returnPct = fund.absolute_return_pct || 0;
            const xirr = fund.xirr_pct;
            const liveNav = fund.live_nav || fund.last_nav || 0;
            
            row.innerHTML = `
                <td class="fund-name-cell">${fund.fund_name}</td>
                <td>₹${(fund.total_invested || 0).toLocaleString('en-IN', { maximumFractionDigits: 0 })}</td>
                <td>₹${(fund.current_value || 0).toLocaleString('en-IN', { maximumFractionDigits: 0 })}</td>
                <td class="${returnPct >= 0 ? 'return-positive' : 'return-negative'}">${returnPct >= 0 ? '▲' : '▼'} ${Math.abs(returnPct).toFixed(2)}%</td>
                <td>${xirr !== null && xirr !== undefined ? xirr + '%' : 'N/A'}</td>
                <td>₹${typeof liveNav === 'number' ? liveNav.toLocaleString('en-IN', { minimumFractionDigits: 2, maximumFractionDigits: 2 }) : liveNav}</td>
                <td><span class="rating-badge rating-${rating.toLowerCase()}">${rating}</span></td>
            `;
            fundsTableBody.appendChild(row);
        });

        // Section 5: Charts
        const fundNames = portfolioData.funds.map(f => f.fund_name);
        const fundValues = portfolioData.funds.map(f => f.current_value || 0);
        const fundXirr = portfolioData.funds.map(f => f.xirr_pct || 0);
        
        const colors = ['#00D26A', '#3B82F6', '#F59E0B', '#EF4444', '#8B5CF6', '#EC4899', '#14B8A6', '#F97316'];
        
        // Destroy existing charts
        if (allocationChart) allocationChart.destroy();
        if (xirrChart) xirrChart.destroy();
        
        // Pie Chart
        const allocationCtx = document.getElementById('allocationChart').getContext('2d');
        allocationChart = new Chart(allocationCtx, {
            type: 'pie',
            data: {
                labels: fundNames,
                datasets: [{
                    data: fundValues,
                    backgroundColor: colors.slice(0, fundNames.length),
                    borderWidth: 0
                }]
            },
            options: {
                responsive: true,
                plugins: {
                    legend: {
                        position: 'bottom',
                        labels: {
                            color: '#94a3b8',
                            padding: 15,
                            font: { size: 11 }
                        }
                    }
                }
            }
        });
        
        // Bar Chart
        const xirrCtx = document.getElementById('xirrChart').getContext('2d');
        xirrChart = new Chart(xirrCtx, {
            type: 'bar',
            data: {
                labels: fundNames,
                datasets: [{
                    label: 'XIRR %',
                    data: fundXirr,
                    backgroundColor: fundXirr.map(x => x >= 0 ? '#22c55e' : '#ef4444'),
                    borderRadius: 6
                }]
            },
            options: {
                responsive: true,
                plugins: {
                    legend: { display: false }
                },
                scales: {
                    y: {
                        grid: { color: '#334155' },
                        ticks: { color: '#94a3b8' }
                    },
                    x: {
                        grid: { display: false },
                        ticks: { color: '#94a3b8', font: { size: 10 } }
                    }
                }
            }
        });

        // Section 6: Recommendations
        const suggestionsList = document.getElementById('rebalancingSuggestions');
        suggestionsList.innerHTML = '';
        
        const suggestions = aiAnalysis.rebalancing_suggestions || [];
        suggestions.forEach(suggestion => {
            const li = document.createElement('li');
            li.textContent = suggestion;
            suggestionsList.appendChild(li);
        });
        
        const warningBox = document.getElementById('warningBox');
        if (aiAnalysis.overlap_warning) {
            warningBox.style.display = 'flex';
            document.getElementById('overlapWarning').textContent = aiAnalysis.overlap_warning;
        } else {
            warningBox.style.display = 'none';
        }
    }

    function showStatus(message, type) {
        statusText.textContent = message;
        statusText.className = type;
    }

    function showLoading(show) {
        spinner.style.display = show ? 'block' : 'none';
    }
});
