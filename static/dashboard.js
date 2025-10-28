// Dashboard functionality
document.addEventListener('DOMContentLoaded', function() {
    // Search functionality
    const searchInput = document.getElementById('searchTickets');
    if (searchInput) {
        searchInput.addEventListener('input', function(e) {
            const searchTerm = e.target.value.toLowerCase();
            const rows = document.querySelectorAll('.table-row');
            
            rows.forEach(row => {
                if (row.classList.contains('empty')) return;
                
                const title = row.querySelector('.ticket-title').textContent.toLowerCase();
                const id = row.querySelector('.col-id').textContent.toLowerCase();
                
                if (title.includes(searchTerm) || id.includes(searchTerm)) {
                    row.style.display = 'grid';
                } else {
                    row.style.display = 'none';
                }
            });
        });
    }

    // Status filter
    const statusFilter = document.getElementById('statusFilter');
    if (statusFilter) {
        statusFilter.addEventListener('change', function(e) {
            const status = e.target.value;
            const rows = document.querySelectorAll('.table-row');
            
            rows.forEach(row => {
                if (status === 'all' || row.getAttribute('data-status') === status) {
                    row.style.display = 'grid';
                } else {
                    row.style.display = 'none';
                }
            });
        });
    }

    // Ticket priority colors
    const priorityColors = {
        'critical': '#e74c3c',
        'high': '#e67e22',
        'medium': '#f1c40f',
        'low': '#95a5a6'
    };

    // Add visual indicators
    document.querySelectorAll('.priority-badge').forEach(badge => {
        const priority = badge.className.split(' ')[1];
        if (priorityColors[priority]) {
            badge.style.backgroundColor = priorityColors[priority] + '20';
            badge.style.color = priorityColors[priority];
        }
    });
});