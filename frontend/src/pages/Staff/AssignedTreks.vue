<template>

    <div class="treks-page">
    
        <div class="page-header">
    
            <div>
    
                <h1>Assigned Treks</h1>
    
                <p>
                    View and manage your assigned trekking expeditions.
                </p>
    
            </div>
    
        </div>
    
        <div class="toolbar">
    
            <input
                type="text"
                placeholder="Search Trek..."
            >
    
            <select>
    
                <option>All Status</option>
    
                <option>Upcoming</option>
    
                <option>Ongoing</option>
    
                <option>Completed</option>
    
            </select>
    
        </div>
    
        <div class="table-card">
    
            <table>
    
                <thead>
    
                    <tr>
    
                        <th>Trek</th>
    
                        <th>Location</th>
    
                        <th>Date</th>
    
                        <th>Participants</th>
    
                        <th>Status</th>
    
                        <th>Actions</th>
    
                    </tr>
    
                </thead>
    
                <tbody>
    
                    <tr>
    
                        <td>Kedarkantha Trek</td>
    
                        <td>Uttarakhand</td>
    
                        <td>15 Aug 2026</td>
    
                        <td>28</td>
    
                        <td>
    
                            <span class="upcoming">
                                Upcoming
                            </span>
    
                        </td>
    
                        <td>
    
                            <button class="view-btn">
                                View
                            </button>
    
                            <button class="attendance-btn">
                                Attendance
                            </button>
    
                        </td>
    
                    </tr>
    
                    <tr>
    
                        <td>Hampta Pass</td>
    
                        <td>Himachal Pradesh</td>
    
                        <td>20 Aug 2026</td>
    
                        <td>18</td>
    
                        <td>
    
                            <span class="ongoing">
                                Ongoing
                            </span>
    
                        </td>
    
                        <td>
    
                            <button class="view-btn">
                                View
                            </button>
    
                            <button class="attendance-btn">
                                Attendance
                            </button>
    
                        </td>
    
                    </tr>
    
                    <tr>
    
                        <td>Valley of Flowers</td>
    
                        <td>Uttarakhand</td>
    
                        <td>02 Jul 2026</td>
    
                        <td>32</td>
    
                        <td>
    
                            <span class="completed">
                                Completed
                            </span>
    
                        </td>
    
                        <td>
    
                            <button class="view-btn">
                                View
                            </button>
    
                        </td>
    
                    </tr>
    
                </tbody>
    
            </table>
    
        </div>
    
    </div>
    
</template>

<style scoped>
.treks-page{
    padding:35px;
}

.page-header{
    margin-bottom:30px;
}

.page-header h1{
    font-size:2rem;
    margin-bottom:8px;
}

.page-header p{
    color:#6b7280;
}

.toolbar{
    display:flex;
    gap:20px;
    margin-bottom:25px;
}

.toolbar input,
.toolbar select{
    padding:12px 16px;
    border:1px solid #ddd;
    border-radius:10px;
    outline:none;
}

.toolbar input{
    width:350px;
}

.table-card{
    background:white;
    border-radius:16px;
    padding:20px;
    box-shadow:0 8px 20px rgba(0,0,0,.08);
    overflow-x:auto;
}

table{
    width:100%;
    border-collapse:collapse;
}

th,
td{
    padding:16px;
    text-align:left;
    border-bottom:1px solid #eee;
}

.upcoming,
.ongoing,
.completed{
    color:white;
    padding:6px 14px;
    border-radius:20px;
    font-size:13px;
}

.upcoming{
    background:#3b82f6;
}

.ongoing{
    background:#f59e0b;
}

.completed{
    background:#22c55e;
}

.view-btn,
.attendance-btn{
    border:none;
    color:white;
    padding:8px 14px;
    border-radius:8px;
    cursor:pointer;
    margin-right:10px;
    transition:.3s;
}

.view-btn{
    background:#3b82f6;
}

.view-btn:hover{
    background:#2563eb;
}

.attendance-btn{
    background:#2ecc71;
}

.attendance-btn:hover{
    background:#27ae60;
}

@media(max-width:768px){

    .toolbar{
        flex-direction:column;
    }

    .toolbar input{
        width:100%;
    }

}
</style>