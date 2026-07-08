document.addEventListener('DOMContentLoaded', function() {
    // 1. DYNAMIC DOCTOR FILTERING & SEARCH
    const searchInput = document.getElementById('doctor-search');
    const deptButtons = document.querySelectorAll('.dept-filter-btn');
    const doctorCards = document.querySelectorAll('.doctor-card-container');

    if (searchInput || deptButtons.length > 0) {
        let activeDept = '';
        let searchQuery = '';

        function filterDoctors() {
            doctorCards.forEach(card => {
                const docName = card.getAttribute('data-name').toLowerCase();
                const docSpec = card.getAttribute('data-spec').toLowerCase();
                const docDept = card.getAttribute('data-dept');
                
                const matchesSearch = docName.includes(searchQuery) || docSpec.includes(searchQuery);
                const matchesDept = activeDept === '' || docDept === activeDept;

                if (matchesSearch && matchesDept) {
                    card.style.display = 'block';
                    // Fade in animation
                    card.style.opacity = '1';
                } else {
                    card.style.display = 'none';
                    card.style.opacity = '0';
                }
            });
        }

        if (searchInput) {
            searchInput.addEventListener('input', function(e) {
                searchQuery = e.target.value.toLowerCase().trim();
                filterDoctors();
            });
        }

        deptButtons.forEach(btn => {
            btn.addEventListener('click', function() {
                deptButtons.forEach(b => b.classList.remove('active'));
                this.classList.add('active');
                activeDept = this.getAttribute('data-dept') || '';
                filterDoctors();
            });
        });
    }

    // 2. INTERACTIVE APPOINTMENT SLOT SELECTOR
    const doctorSelect = document.getElementById('id_doctor');
    const dateInput = document.getElementById('id_appointment_date');
    const timeSlotHiddenInput = document.getElementById('id_time_slot');
    const slotsContainer = document.getElementById('slots-container');

    // Standard slots definition
    const timeSlots = [
        '09:00 AM - 10:00 AM',
        '10:00 AM - 11:00 AM',
        '11:00 AM - 12:00 PM',
        '12:00 PM - 01:00 PM',
        '02:00 PM - 03:00 PM',
        '03:00 PM - 04:00 PM',
        '04:00 PM - 05:00 PM'
    ];

    if (doctorSelect && dateInput && slotsContainer) {
        // Set min date of date picker to today to prevent booking in the past
        const today = new Date().toISOString().split('T')[0];
        dateInput.setAttribute('min', today);

        // Hide default Django time_slot input since we'll use our custom container
        timeSlotHiddenInput.style.display = 'none';

        function updateSlots() {
            const doctorId = doctorSelect.value;
            const dateVal = dateInput.value;

            if (!doctorId || !dateVal) {
                slotsContainer.innerHTML = '<p class="text-muted text-center w-100 py-3">Please select a doctor and appointment date to see available time slots.</p>';
                timeSlotHiddenInput.value = '';
                return;
            }

            slotsContainer.innerHTML = '<div class="text-center w-100 py-3"><div class="spinner-border text-primary spinner-border-sm" role="status"></div> Loading available slots...</div>';

            // Fetch booked slots via AJAX API
            fetch(`/api/booked-slots/?doctor_id=${doctorId}&date=${dateVal}`)
                .then(response => response.json())
                .then(data => {
                    const bookedSlots = data.booked_slots || [];
                    slotsContainer.innerHTML = ''; // Clear container

                    timeSlots.forEach(slot => {
                        const isBooked = bookedSlots.includes(slot);
                        const slotDiv = document.createElement('div');
                        slotDiv.className = `slot-option ${isBooked ? 'disabled' : ''}`;
                        slotDiv.textContent = slot;

                        if (!isBooked) {
                            slotDiv.addEventListener('click', function() {
                                // Deselect all other slots
                                document.querySelectorAll('.slot-option').forEach(s => s.classList.remove('selected'));
                                // Select this slot
                                this.classList.add('selected');
                                // Set value in hidden input field
                                timeSlotHiddenInput.value = slot;
                            });
                        }

                        slotsContainer.appendChild(slotDiv);
                    });

                    // Retain previously selected slot if it's still available
                    const prevVal = timeSlotHiddenInput.value;
                    if (prevVal && !bookedSlots.includes(prevVal)) {
                        const optionToSelect = Array.from(slotsContainer.children).find(child => child.textContent === prevVal);
                        if (optionToSelect) {
                            optionToSelect.classList.add('selected');
                        }
                    } else {
                        timeSlotHiddenInput.value = '';
                    }
                })
                .catch(error => {
                    console.error('Error fetching booked slots:', error);
                    slotsContainer.innerHTML = '<p class="text-danger text-center w-100 py-3">Failed to load time slots. Please try again.</p>';
                });
        }

        // Add change event listeners
        doctorSelect.addEventListener('change', updateSlots);
        dateInput.addEventListener('change', updateSlots);

        // Run initial slot update if values already exist (e.g. form errors or redirected with query values)
        if (doctorSelect.value && dateInput.value) {
            updateSlots();
        }
    }
});
