
<template>
    <div class="staff-page container-fluid">
  
      <!-- Page Header -->
      <div class="staff-header">
        <div>
          <h2>Staff Management</h2>
          <p>Manage your trekking staff members</p>
        </div>
  
        <button
          class="btn btn-primary add-staff-btn"
          @click="openAddForm"
        >
          + Add Staff
        </button>
      </div>
  
  
      <!-- Success and Error Messages -->
      <div v-if="success" class="alert alert-success">
        {{ success }}
      </div>
  
      <div v-if="error" class="alert alert-danger">
        {{ error }}
      </div>
  
  
      <!-- Staff Statistics -->
      <div class="row g-3 staff-stats">
  
        <div class="col-md-4">
          <div class="stat-card">
            <div class="stat-label">Total Staff</div>
            <div class="stat-value">{{ totalStaff }}</div>
            <div class="stat-description">Registered staff members</div>
          </div>
        </div>
  
        <div class="col-md-4">
          <div class="stat-card">
            <div class="stat-label">Active Staff</div>
            <div class="stat-value text-success">{{ activeStaff }}</div>
            <div class="stat-description">Currently active accounts</div>
          </div>
        </div>
  
        <div class="col-md-4">
          <div class="stat-card">
            <div class="stat-label">Inactive Staff</div>
            <div class="stat-value text-danger">{{ inactiveStaff }}</div>
            <div class="stat-description">Deactivated accounts</div>
          </div>
        </div>
  
      </div>
  
  
      <!-- Add / Edit Staff Form -->
      <div v-if="showForm" class="staff-form-card">
  
        <div class="form-heading">
          <div>
            <h5>{{ editingStaffId ? 'Edit Staff Member' : 'Add New Staff' }}</h5>
            <p>
              {{ editingStaffId
                ? 'Update the staff member details'
                : 'Create a new staff account'
              }}
            </p>
          </div>
        </div>
  
        <form @submit.prevent="saveStaff">
  
          <div class="row g-3">
  
            <div class="col-md-6">
              <label class="form-label">Username</label>
              <input
                v-model="form.username"
                type="text"
                class="form-control"
                placeholder="Enter username"
                required
              />
            </div>
  
            <div class="col-md-6">
              <label class="form-label">Email Address</label>
              <input
                v-model="form.email"
                type="email"
                class="form-control"
                placeholder="Enter email address"
                required
              />
            </div>
  
            <div v-if="!editingStaffId" class="col-md-6">
              <label class="form-label">Password</label>
              <input
                v-model="form.password"
                type="password"
                class="form-control"
                placeholder="Minimum 8 characters"
                minlength="8"
                required
              />
            </div>
  
            <div class="col-md-6">
              <label class="form-label">Phone Number</label>
              <input
                v-model="form.phone"
                type="text"
                class="form-control"
                placeholder="Enter phone number"
              />
            </div>
  
          </div>
  
          <div class="form-actions">
            <button
              type="submit"
              class="btn btn-primary"
              :disabled="saving"
            >
              {{ saving
                ? 'Saving...'
                : (editingStaffId ? 'Update Staff' : 'Create Staff')
              }}
            </button>
  
            <button
              type="button"
              class="btn btn-outline-secondary"
              @click="resetForm"
            >
              Cancel
            </button>
          </div>
  
        </form>
      </div>
  
  
      <!-- Staff List -->
      <div class="staff-list-card">
  
        <div class="list-header">
          <div>
            <h5>All Staff Members</h5>
            <p>View and manage registered staff accounts</p>
          </div>
  
          <div class="search-box">
            <input
              v-model="search"
              type="text"
              class="form-control"
              placeholder="Search staff..."
            />
          </div>
        </div>
  
  
        <!-- Loading State -->
        <div v-if="loading" class="loading-state">
          <div class="spinner-border text-primary"></div>
          <p>Loading staff members...</p>
        </div>
  
  
        <!-- Staff Table -->
        <div v-else class="table-responsive">
  
          <table class="table staff-table align-middle">
  
            <thead>
              <tr>
                <th>Staff ID</th>
                <th>Username</th>
                <th>Email</th>
                <th>Phone</th>
                <th>Status</th>
                <th>Joined On</th>
                <th>Actions</th>
              </tr>
            </thead>
  
            <tbody>
  
              <tr
                v-for="member in filteredStaff"
                :key="member.id"
              >
                <td>#{{ member.id }}</td>
  
                <td class="staff-name">
                  {{ member.username }}
                </td>
  
                <td>{{ member.email }}</td>
  
                <td>{{ member.phone || '-' }}</td>
  
                <td>
                  <span
                    class="status-badge"
                    :class="member.is_active ? 'active' : 'inactive'"
                  >
                    {{ member.is_active ? 'Active' : 'Inactive' }}
                  </span>
                </td>
  
                <td>{{ formatDate(member.created_at) }}</td>
  
                <td>
                  <div class="action-buttons">
  
                    <button
                      class="btn btn-sm btn-outline-primary"
                      @click="editStaff(member)"
                    >
                      Edit
                    </button>
  
                    <button
                      v-if="member.is_active"
                      class="btn btn-sm btn-outline-danger"
                      @click="deactivateStaff(member)"
                    >
                      Deactivate
                    </button>
  
                  </div>
                </td>
              </tr>
  
              <tr v-if="filteredStaff.length === 0">
                <td colspan="7" class="empty-state">
                  No staff members found.
                </td>
              </tr>
  
            </tbody>
          </table>
  
        </div>
  
      </div>
  
    </div>
</template>


<script setup>
import { ref, computed, onMounted } from 'vue';
import api from '@/services/api';
const staff = ref([]);
const loading = ref(false);
const saving = ref(false);
const error = ref('');
const success = ref('');
const search = ref('');
const showForm = ref(false);
const editingStaffId = ref(null);
const form  =  ref ({
    username: '',
    email: '',
    password: '',
    phone: '',
})

const totalStaff = computed(() => staff.value.length);
const activeStaff = computed(() => staff.value.filter(member => member.is_active).length);
const inactiveStaff = computed(() => staff.value.filter(member => !member.is_active).length);
const filteredStaff = computed(() => {
    const query = search.value.trim().toLowerCase().trim();
    if (!search.value) return staff.value;
    return staff.value.filter(member =>
        member.username?.toLowerCase().includes(query) ||
        member.email?.toLowerCase().includes(query) ||
        member.phone?.toLowerCase().includes(query)
    );
});

async function fetchStaff() {
    loading.value = true
    error.value = ''
    try{
        const response  = await api.get('/admin/staff')
        const data = response.data
        staff.value = Array.isArray(data) ? data : (data.staff || data.users || [])
    }
    catch (err){
        error.value = 'Failed to load staff members. Please try again later.'
        console.error(err)
    }
    finally{
        loading.value = false
    }

}
function resetForm(){
    form.value = {
        username: '',
        email: '',
        password: '',
        phone: '',
    }
    editingStaffId.value = null
    showForm.value = false

}

function openAddForm(){
    resetForm()
    showForm.value = true
}

async function saveStaff() {
  error.value = ''
  success.value = ''

  saving.value = true

  try {
    if (editingStaffId.value) {


    await api.put(
        `/admin/staff/${editingStaffId.value}`,
        {
          username: form.value.username,
          email: form.value.email,
          phone: form.value.phone
        }
      )

      success.value = 'Staff details updated successfully!'

    } else {

      await api.post('/admin/staff', form.value)

      success.value = 'New staff member added successfully!'
    }

    resetForm()
    await fetchStaff()

  } catch (err) {
    error.value =
      err.response?.data?.message ||
      err.response?.data?.error ||
      'Unable to save staff details.'

  } finally {
    saving.value = false
  }
}

function editStaff(member) {
  editingStaffId.value = member.id

  form.value = {
    username: member.username,
    email: member.email,
    password: '',
    phone: member.phone || ''
  }

  error.value = ''
  success.value = ''
  showForm.value = true
}

// 10. Deactivate a staff member
async function deactivateStaff(member) {
  const confirmed = window.confirm(
    `Are you sure you want to deactivate ${member.username}?`
  )

  if (!confirmed) return

  error.value = ''
  success.value = ''

  try {
    await api.delete(`/admin/staff/${member.id}`)

    success.value = 'Staff member deactivated successfully!'

    await fetchStaff()

  } catch (err) {
    error.value =
      err.response?.data?.message ||
      err.response?.data?.error ||
      'Unable to deactivate staff member.'
  }
}

// 11. Format joining date
function formatDate(value) {
  if (!value) return '-'

  return new Date(value).toLocaleDateString('en-IN')
}

// 12. Fetch staff when component loads
onMounted(() => {
  fetchStaff()
})

</script>
  
<style scoped>
  
  /* Main page */
  
  .staff-page {
    padding: 28px;
    max-width: 1500px;
    margin: 0 auto;
    color: #1e293b;
  }
  
  
  /* Page Header */
  
  .staff-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 28px;
  }
  
  .staff-header h2 {
    font-size: 26px;
    font-weight: 700;
    margin-bottom: 6px;
    color: #1e293b;
  }
  
  .staff-header p {
    color: #64748b;
    font-size: 14px;
    margin: 0;
  }
  
  .add-staff-btn {
    padding: 10px 18px;
    border-radius: 8px;
    font-weight: 600;
  }
  
  
  /* Statistics Cards */
  
  .staff-stats {
    margin-bottom: 25px;
  }
  
  .stat-card {
    background: #ffffff;
    border: 1px solid #e8edf3;
    border-radius: 12px;
    padding: 22px;
    height: 100%;
    transition: transform 0.2s, box-shadow 0.2s;
  }
  
  .stat-card:hover {
    transform: translateY(-3px);
    box-shadow: 0 6px 18px rgba(15, 23, 42, 0.06);
  }
  
  .stat-label {
    color: #64748b;
    font-size: 14px;
    font-weight: 500;
  }
  
  .stat-value {
    font-size: 29px;
    font-weight: 700;
    margin: 10px 0 4px;
  }
  
  .stat-description {
    color: #94a3b8;
    font-size: 12px;
  }
  
  
  /* Add / Edit Form */
  
  .staff-form-card {
    background: #ffffff;
    border: 1px solid #e8edf3;
    border-radius: 12px;
    padding: 24px;
    margin-bottom: 25px;
  }
  
  .form-heading {
    margin-bottom: 22px;
  }
  
  .form-heading h5 {
    font-size: 18px;
    font-weight: 700;
    margin-bottom: 5px;
  }
  
  .form-heading p {
    color: #64748b;
    font-size: 13px;
    margin: 0;
  }
  
  .form-label {
    color: #475569;
    font-weight: 600;
    font-size: 13px;
  }
  
  .form-control {
    border: 1px solid #dce3ec;
    border-radius: 8px;
    padding: 10px 12px;
    font-size: 14px;
  }
  
  .form-control:focus {
    border-color: #6478e8;
    box-shadow: 0 0 0 3px rgba(100, 120, 232, 0.12);
  }
  
  .form-actions {
    display: flex;
    gap: 10px;
    margin-top: 22px;
  }
  
  
  /* Staff List */
  
  .staff-list-card {
    background: #ffffff;
    border: 1px solid #e8edf3;
    border-radius: 12px;
    overflow: hidden;
  }
  
  .list-header {
    padding: 22px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 15px;
    border-bottom: 1px solid #edf0f4;
  }
  
  .list-header h5 {
    font-size: 17px;
    font-weight: 700;
    margin-bottom: 5px;
  }
  
  .list-header p {
    color: #64748b;
    font-size: 13px;
    margin: 0;
  }
  
  .search-box {
    width: 280px;
  }
  
  
  /* Staff Table */
  
  .staff-table {
    margin-bottom: 0;
    font-size: 13px;
  }
  
  .staff-table thead th {
    background: #f8fafc;
    color: #64748b;
    font-size: 11px;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.4px;
    padding: 15px;
    white-space: nowrap;
    border-bottom: 1px solid #e8edf3;
  }
  
  .staff-table tbody td {
    padding: 16px 15px;
    color: #475569;
    border-bottom: 1px solid #f1f5f9;
    white-space: nowrap;
  }
  
  .staff-table tbody tr:last-child td {
    border-bottom: none;
  }
  
  .staff-table tbody tr:hover {
    background: #fafbfe;
  }
  
  .staff-name {
    font-weight: 600;
    color: #1e293b !important;
  }
  
  
  /* Status Badges */
  
  .status-badge {
    display: inline-block;
    padding: 6px 11px;
    border-radius: 20px;
    font-size: 11px;
    font-weight: 600;
  }
  
  .status-badge.active {
    background: #dcfce7;
    color: #15803d;
  }
  
  .status-badge.inactive {
    background: #fee2e2;
    color: #b91c1c;
  }
  
  
  /* Action Buttons */
  
  .action-buttons {
    display: flex;
    gap: 7px;
  }
  
  .action-buttons .btn {
    font-size: 12px;
    padding: 5px 10px;
    border-radius: 6px;
  }
  
  
  /* Loading and Empty States */
  
  .loading-state {
    padding: 45px 20px;
    text-align: center;
    color: #64748b;
  }
  
  .loading-state p {
    font-size: 13px;
    margin-top: 12px;
  }
  
  .empty-state {
    text-align: center;
    padding: 35px !important;
    color: #94a3b8 !important;
  }
  
  
  /* Alerts */
  
  .alert {
    border-radius: 9px;
    font-size: 14px;
  }
  
  
  /* Responsive Design */
  
  @media (max-width: 768px) {
  
    .staff-page {
      padding: 16px;
    }
  
    .staff-header {
      align-items: flex-start;
      gap: 15px;
    }
  
    .staff-header h2 {
      font-size: 21px;
    }
  
    .add-staff-btn {
      white-space: nowrap;
    }
  
    .list-header {
      align-items: stretch;
      flex-direction: column;
    }
  
    .search-box {
      width: 100%;
    }
  
    .staff-table {
      min-width: 850px;
    }
  
  }
  
  </style>