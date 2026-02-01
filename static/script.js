document.addEventListener('DOMContentLoaded', () => {
    // Subject Form
    document.getElementById('subject-form').addEventListener('submit', async (e) => {
        e.preventDefault();
        const id = document.getElementById('subject-id').value;
        const name = document.getElementById('subject-name').value;
        const separate = document.getElementById('subject-separate').checked;
        await fetch('/subjects', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ id, name, separate })
        });
        updateLists();
        document.getElementById('subject-form').reset();
    });

    // Teacher Form
    document.getElementById('teacher-form').addEventListener('submit', async (e) => {
        e.preventDefault();
        const id = document.getElementById('teacher-id').value;
        const name = document.getElementById('teacher-name').value;
        const subjectsStr = document.getElementById('teacher-subjects').value;
        const subjects = subjectsStr.split(',').map(s => s.trim());
        await fetch('/teachers', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ id, name, subjects })
        });
        updateLists();
        document.getElementById('teacher-form').reset();
    });

    // Classroom Form
    document.getElementById('classroom-form').addEventListener('submit', async (e) => {
        e.preventDefault();
        const id = document.getElementById('classroom-id').value;
        const name = document.getElementById('classroom-name').value;
        await fetch('/classrooms', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ id, name })
        });
        updateLists();
        document.getElementById('classroom-form').reset();
    });

    // Assignment Form
    document.getElementById('assignment-form').addEventListener('submit', async (e) => {
        e.preventDefault();
        const id = document.getElementById('assign-id').value;
        const teacher_id = document.getElementById('assign-teacher').value;
        const subject_id = document.getElementById('assign-subject').value;
        const classroom_id = document.getElementById('assign-classroom').value;
        const periods_per_week = parseInt(document.getElementById('assign-periods').value);
        await fetch('/assignments', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ id, teacher_id, subject_id, classroom_id, periods_per_week })
        });
        updateLists();
        document.getElementById('assignment-form').reset();
    });

    // Generate Schedule
    document.getElementById('generate-btn').addEventListener('click', async () => {
        const response = await fetch('/generate-schedule');
        if (response.ok) {
            const schedule = await response.json();
            displaySchedule(schedule);
        } else {
            const err = await response.json();
            alert("Error: " + err.detail);
        }
    });

    async function updateLists() {
        const subs = await (await fetch('/subjects')).json();
        document.getElementById('subjects-list').innerHTML = subs.map(s => `<li>${s.id}: ${s.name} ${s.separate ? '(Separate)' : ''}</li>`).join('');

        const ts = await (await fetch('/teachers')).json();
        document.getElementById('teachers-list').innerHTML = ts.map(t => `<li>${t.id}: ${t.name} (${t.subjects.join(', ')})</li>`).join('');

        const cls = await (await fetch('/classrooms')).json();
        document.getElementById('classrooms-list').innerHTML = cls.map(c => `<li>${c.id}: ${c.name}</li>`).join('');

        const as = await (await fetch('/assignments')).json();
        document.getElementById('assignments-list').innerHTML = as.map(a => `<li>${a.id}: T:${a.teacher_id} S:${a.subject_id} C:${a.classroom_id} P:${a.periods_per_week}</li>`).join('');

        // Update Dropdowns
        const teacherSelect = document.getElementById('assign-teacher');
        teacherSelect.innerHTML = ts.map(t => `<option value="${t.id}">${t.name} (${t.id})</option>`).join('');

        const subjectSelect = document.getElementById('assign-subject');
        subjectSelect.innerHTML = subs.map(s => `<option value="${s.id}">${s.name} (${s.id})</option>`).join('');

        const classroomSelect = document.getElementById('assign-classroom');
        classroomSelect.innerHTML = cls.map(c => `<option value="${c.id}">${c.name} (${c.id})</option>`).join('');
    }

    function displaySchedule(schedule) {
        const container = document.getElementById('schedule-result');
        container.innerHTML = '';

        const byClass = {};
        schedule.forEach(entry => {
            if (!byClass[entry.classroom_id]) byClass[entry.classroom_id] = [];
            byClass[entry.classroom_id].push(entry);
        });

        const days = ["Mon", "Tue", "Wed", "Thu", "Fri"];

        for (const classroomId in byClass) {
            const h3 = document.createElement('h3');
            h3.textContent = "Classroom: " + classroomId;
            container.appendChild(h3);

            const table = document.createElement('table');
            const thead = document.createElement('thead');
            const headerRow = document.createElement('tr');
            headerRow.innerHTML = '<th>Period</th>' + days.map(d => `<th>${d}</th>`).join('');
            thead.appendChild(headerRow);
            table.appendChild(thead);

            const tbody = document.createElement('tbody');
            for (let p = 0; p < 6; p++) {
                const tr = document.createElement('tr');
                tr.innerHTML = `<td>${p + 1}</td>`;
                for (let d = 0; d < 5; d++) {
                    const entry = byClass[classroomId].find(e => e.day === d && e.period === p);
                    tr.innerHTML += `<td>${entry ? `<strong>${entry.subject_id}</strong><br><small>${entry.teacher_id}</small>` : '-'}</td>`;
                }
                tbody.appendChild(tr);
            }
            table.appendChild(tbody);
            container.appendChild(table);
        }
    }

    updateLists();
});
