/**
 * Debug Tools for Heat Pump Dashboard
 * Shows every register for the active provider/controller: raw value from H66,
 * converted value and latest value stored in InfluxDB.
 */

let debugData = null;

function openDebugModal() {
    bootstrap.Modal.getOrCreateInstance(document.getElementById('debugModal')).show();
    loadDebugData();
}

function escapeHtml(v) {
    return String(v ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
}

async function loadDebugData() {
    document.getElementById('debug-content').innerHTML = `
        <div class="text-center text-muted p-4">
            <i class="fas fa-spinner fa-spin fa-2x"></i>
            <p class="mt-2">Hämtar värden från H66 och InfluxDB...</p>
        </div>`;
    document.getElementById('debug-alerts').innerHTML = '';

    try {
        const response = await fetch('/api/debug/all-metrics');
        if (!response.ok) throw new Error(`HTTP ${response.status}`);
        debugData = await response.json();
    } catch (error) {
        document.getElementById('debug-content').innerHTML = `
            <div class="alert alert-danger">
                <i class="fas fa-exclamation-triangle me-2"></i>
                <strong>Fel:</strong> Kunde inte hämta debugdata. ${escapeHtml(error.message)}
            </div>`;
        return;
    }

    const d = debugData;
    document.getElementById('debug-brand').textContent =
        `${d.display_name} (${d.brand}${d.controller ? ' / ' + d.controller : ''})`;
    document.getElementById('debug-timestamp').textContent = new Date(d.timestamp).toLocaleString('sv-SE');

    const alerts = [];
    if (d.h66_error) {
        alerts.push(`<div class="alert alert-warning py-2 small mb-2"><i class="fas fa-plug me-1"></i>
            H66 (${escapeHtml(d.h66_ip || '-')}) svarade inte: ${escapeHtml(d.h66_error)}. Rå-kolumnen är tom.</div>`);
    }
    if (d.db_error) {
        alerts.push(`<div class="alert alert-warning py-2 small mb-2"><i class="fas fa-database me-1"></i>
            InfluxDB: ${escapeHtml(d.db_error)}</div>`);
    }
    document.getElementById('debug-alerts').innerHTML = alerts.join('');

    filterDebugTable();
}

// A row deviates if it is defined but H66 does not report it, or H66 reports it but it is not defined
function isDeviating(r) {
    return (r.defined && r.raw === null && debugData && !debugData.h66_error) || (!r.defined && r.raw !== null);
}

function fmtDebug(v) {
    if (v === null || v === undefined) return '<span class="text-muted">-</span>';
    if (typeof v === 'number' && !Number.isInteger(v)) return v.toFixed(1);
    return escapeHtml(v);
}

function renderDebugTable(rows) {
    if (!rows.length) {
        document.getElementById('debug-content').innerHTML =
            '<div class="alert alert-info small">Inga register matchar.</div>';
        return;
    }

    let html = `
        <div class="table-responsive">
            <table class="table table-sm table-hover align-middle small">
                <thead class="table-dark sticky-top">
                    <tr>
                        <th>Register</th>
                        <th>Namn</th>
                        <th class="text-end">Rå (H66)</th>
                        <th class="text-end">Värde</th>
                        <th>Enhet</th>
                        <th>Typ</th>
                        <th class="text-end">Lagrat</th>
                        <th>Lagrat tid</th>
                    </tr>
                </thead>
                <tbody>`;

    rows.forEach(r => {
        let rowClass = '';
        let badge = '';
        if (!r.defined && r.raw !== null) {
            rowClass = 'table-warning';
            badge = ' <span class="badge bg-warning text-dark">ej definierad</span>';
        } else if (r.defined && r.raw === null && !debugData.h66_error) {
            rowClass = 'text-muted';
            badge = ' <span class="badge bg-secondary">saknas i H66</span>';
        } else if (!r.defined) {
            rowClass = 'text-muted';
            badge = ' <span class="badge bg-secondary">endast i DB</span>';
        }
        const time = r.stored_time
            ? new Date(r.stored_time).toLocaleString('sv-SE', { month: 'short', day: 'numeric', hour: '2-digit', minute: '2-digit', second: '2-digit' })
            : '';

        html += `
            <tr class="${rowClass}">
                <td><code>${escapeHtml(r.register_id)}</code></td>
                <td title="${escapeHtml(r.description)}">
                    ${r.label ? `<strong>${escapeHtml(r.label)}</strong> ` : ''}${r.name ? `<code>${escapeHtml(r.name)}</code>` : ''}${badge}
                    ${r.description ? `<div class="text-muted" style="font-size: 0.75rem">${escapeHtml(r.description)}</div>` : ''}
                </td>
                <td class="text-end font-monospace">${fmtDebug(r.raw)}</td>
                <td class="text-end font-monospace fw-bold">${fmtDebug(r.value)}</td>
                <td>${escapeHtml(r.unit)}</td>
                <td>${r.type ? `<span class="badge bg-light text-dark border">${escapeHtml(r.type)}</span>` : ''}</td>
                <td class="text-end font-monospace">${fmtDebug(r.stored_value)}</td>
                <td class="text-muted text-nowrap">${time}</td>
            </tr>`;
    });

    html += '</tbody></table></div>';
    document.getElementById('debug-content').innerHTML = html;
}

function filterDebugTable() {
    if (!debugData || !debugData.registers) return;

    const term = document.getElementById('debug-search').value.toLowerCase();
    const onlyDeviating = document.getElementById('debug-only-missing').checked;

    const rows = debugData.registers.filter(r =>
        (!onlyDeviating || isDeviating(r)) &&
        [r.register_id, r.label, r.name, r.description].some(v => (v || '').toLowerCase().includes(term))
    );
    renderDebugTable(rows);

    const d = debugData;
    document.getElementById('debug-metric-count').textContent =
        `visar ${rows.length} av ${d.registers.length} · ${d.total_defined} definierade · ` +
        `${d.total_h66} från H66 · ${d.total_unknown} ej definierade`;
}

function copyDebugJSON() {
    if (!debugData) return;

    const btn = document.getElementById('btn-copy-debug');
    const original = btn.innerHTML;
    const text = JSON.stringify(debugData, null, 2);
    // navigator.clipboard only exists on https/localhost, the dashboard usually runs on plain http
    // The textarea must live inside the modal, otherwise Bootstrap's focus trap steals focus and the selection is empty
    const copy = navigator.clipboard && window.isSecureContext
        ? navigator.clipboard.writeText(text)
        : new Promise((resolve, reject) => {
            const ta = document.createElement('textarea');
            ta.value = text;
            ta.style.position = 'fixed';
            ta.style.opacity = '0';
            (document.getElementById('debugModal') || document.body).appendChild(ta);
            ta.focus();
            ta.select();
            const ok = ta.selectionEnd - ta.selectionStart === text.length && document.execCommand('copy');
            ta.remove();
            ok ? resolve() : reject(new Error('execCommand copy failed'));
        });
    copy.then(() => {
        btn.innerHTML = '<i class="fas fa-check"></i> Kopierat!';
        btn.classList.replace('btn-primary', 'btn-success');
        setTimeout(() => {
            btn.innerHTML = original;
            btn.classList.replace('btn-success', 'btn-primary');
        }, 2000);
    }).catch(err => {
        console.error('Failed to copy:', err);
        alert('Kunde inte kopiera till urklipp');
    });
}

document.addEventListener('DOMContentLoaded', () => {
    document.getElementById('btn-debug')?.addEventListener('click', openDebugModal);
    document.getElementById('btn-refresh-debug')?.addEventListener('click', loadDebugData);
    document.getElementById('btn-copy-debug')?.addEventListener('click', copyDebugJSON);
    document.getElementById('debug-search')?.addEventListener('input', filterDebugTable);
    document.getElementById('debug-only-missing')?.addEventListener('change', filterDebugTable);
});
