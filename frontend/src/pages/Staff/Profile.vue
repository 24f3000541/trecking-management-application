<template>
    <div class="profile-page">
  
      <!-- Page Header -->
      <header class="page-header">
        <div>
          <p class="eyebrow">STAFF WORKSPACE</p>
          <h1>My Profile</h1>
          <p class="subtitle">
            View and update your personal account information.
          </p>
        </div>
  
        <button
          type="button"
          class="refresh-button"
          :disabled="loading || saving"
          @click="loadProfile"
        >
          <i class="bi bi-arrow-clockwise"></i>
          Refresh
        </button>
      </header>
  
  
      <!-- Success Message -->
      <div
        v-if="success"
        class="success-message"
        role="status"
      >
        <i class="bi bi-check-circle-fill"></i>
        {{ success }}
      </div>
  
  
      <!-- Error Message -->
      <div
        v-if="error"
        class="error-message"
        role="alert"
      >
        <i class="bi bi-exclamation-circle-fill"></i>
        <span>{{ error }}</span>
  
        <button
          type="button"
          @click="loadProfile"
        >
          Retry
        </button>
      </div>
  
  
      <!-- Loading State -->
      <div
        v-if="loading"
        class="loading-state"
      >
        <i class="bi bi-arrow-repeat loading-icon"></i>
        <p>Loading your profile...</p>
      </div>
  
  
      <template v-else-if="profile.id">
  
        <!-- Profile Overview -->
        <section class="profile-overview">
  
          <div class="profile-avatar">
            {{ profile.username.charAt(0).toUpperCase() || 'S' }}
          </div>
  
          <div class="profile-overview-info">
            <h2>{{ profile.username }}</h2>
            <p>{{ profile.email }}</p>
  
            <div class="profile-tags">
              <span class="role-badge">
                <i class="bi bi-person-badge"></i>
                TREK STAFF
              </span>
  
              <span
                class="account-badge"
                :class="profile.is_active ? 'active' : 'inactive'"
              >
                <i class="bi bi-circle-fill"></i>
                {{ profile.is_active ? 'ACTIVE ACCOUNT' : 'INACTIVE ACCOUNT' }}
              </span>
            </div>
          </div>
  
          <div class="profile-id">
            <span>STAFF ID</span>
            <strong>#{{ profile.id }}</strong>
          </div>
  
        </section>
  
  
        <!-- Profile Form -->
        <section class="profile-card">
  
          <div class="section-header">
            <div>
              <h2>Personal Information</h2>
              <p>
                Update your username and contact information.
              </p>
            </div>
  
            <i class="bi bi-person-lines-fill section-icon"></i>
          </div>
  
  
          <form @submit.prevent="saveProfile">
  
            <div class="form-grid">
  
              <!-- Username -->
              <div class="form-group">
  
                <label for="username">
                  Username
                  <span class="required">*</span>
                </label>
  
                <div class="input-wrapper">
                  <i class="bi bi-person"></i>
  
                  <input
                    id="username"
                    v-model.trim="form.username"
                    type="text"
                    placeholder="Enter your username"
                    maxlength="80"
                    required
                    autocomplete="username"
                    :disabled="saving"
                  />
                </div>
  
                <small>
                  This username is used when logging in.
                </small>
  
              </div>
  
  
              <!-- Email -->
              <div class="form-group">
  
                <label for="email">
                  Email Address
                  <span class="required">*</span>
                </label>
  
                <div class="input-wrapper">
                  <i class="bi bi-envelope"></i>
  
                  <input
                    id="email"
                    v-model.trim="form.email"
                    type="email"
                    placeholder="Enter your email"
                    maxlength="120"
                    required
                    autocomplete="email"
                    :disabled="saving"
                  />
                </div>
  
                <small>
                  Use a valid email address.
                </small>
  
              </div>
  
  
              <!-- Phone -->
              <div class="form-group">
  
                <label for="phone">
                  Phone Number
                </label>
  
                <div class="input-wrapper">
                  <i class="bi bi-telephone"></i>
  
                  <input
                    id="phone"
                    v-model.trim="form.phone"
                    type="tel"
                    placeholder="Enter your phone number"
                    maxlength="20"
                    autocomplete="tel"
                    :disabled="saving"
                  />
                </div>
  
                <small>
                  Phone number is optional.
                </small>
  
              </div>
  
  
              <!-- Staff ID -->
              <div class="form-group">
  
                <label>Staff ID</label>
  
                <div class="readonly-field">
                  <i class="bi bi-person-vcard"></i>
                  <span>#{{ profile.id }}</span>
                  <i class="bi bi-lock-fill readonly-lock"></i>
                </div>
  
                <small>
                  Staff ID cannot be changed.
                </small>
  
              </div>
  
  
              <!-- Role -->
              <div class="form-group">
  
                <label>Account Role</label>
  
                <div class="readonly-field">
                  <i class="bi bi-shield-check"></i>
                  <span>{{ profile.role }}</span>
                  <i class="bi bi-lock-fill readonly-lock"></i>
                </div>
  
                <small>
                  Contact Admin for account-related changes.
                </small>
  
              </div>
  
  
              <!-- Registration Date -->
              <div class="form-group">
  
                <label>Member Since</label>
  
                <div class="readonly-field">
                  <i class="bi bi-calendar-check"></i>
                  <span>{{ formatDate(profile.created_at) }}</span>
                  <i class="bi bi-lock-fill readonly-lock"></i>
                </div>
  
                <small>
                  Your account registration date.
                </small>
  
              </div>
  
            </div>
  
  
            <!-- Form Footer -->
            <div class="form-footer">
  
              <p class="form-note">
                <i class="bi bi-shield-lock"></i>
                Your account role and activation status are managed by Admin.
              </p>
  
              <div class="form-actions">
  
                <button
                  type="button"
                  class="reset-button"
                  :disabled="saving || !hasChanges"
                  @click="resetForm"
                >
                  <i class="bi bi-arrow-counterclockwise"></i>
                  Reset
                </button>
  
                <button
                  type="submit"
                  class="save-button"
                  :disabled="saving || !hasChanges || !isFormValid"
                >
                  <i class="bi bi-check2-circle"></i>
  
                  {{ saving ? 'Saving...' : 'Save Changes' }}
                </button>
  
              </div>
  
            </div>
  
          </form>
  
        </section>
  
  
        <!-- Account Security Information -->
        <section class="security-card">
  
          <div class="security-icon">
            <i class="bi bi-shield-check"></i>
          </div>
  
          <div>
            <h3>Account Security</h3>
            <p>
              Your account access and Staff permissions are controlled
              by the Admin. Profile updates do not change your role,
              password or account activation status.
            </p>
          </div>
  
        </section>
  
      </template>
  
  
      <!-- No Profile -->
      <div
        v-else-if="!loading"
        class="empty-state"
      >
        <i class="bi bi-person-exclamation"></i>
        <h3>Profile unavailable</h3>
        <p>
          We could not retrieve your Staff profile.
        </p>
  
        <button
          type="button"
          class="save-button"
          @click="loadProfile"
        >
          Try Again
        </button>
      </div>
  
    </div>
  </template>
  
  
  <script setup>
  import { ref, computed, onMounted } from 'vue'
  import api from '@/services/api'
  
  
  // ---------------------------------------------------
  // PAGE STATES
  // ---------------------------------------------------
  
  const loading = ref(true)
  const saving = ref(false)
  
  const error = ref('')
  const success = ref('')
  
  
  // ---------------------------------------------------
  // PROFILE DATA
  // ---------------------------------------------------
  
  const profile = ref({
    id: null,
    username: '',
    email: '',
    phone: '',
    role: 'STAFF',
    is_active: true,
    created_at: null
  })
  
  
  // ---------------------------------------------------
  // EDITABLE FORM
  // ---------------------------------------------------
  
  const form = ref({
    username: '',
    email: '',
    phone: ''
  })
  
  
  // ---------------------------------------------------
  // ORIGINAL VALUES
  // ---------------------------------------------------
  
  const originalForm = ref({
    username: '',
    email: '',
    phone: ''
  })
  
  
  // ---------------------------------------------------
  // CHECK FOR UNSAVED CHANGES
  // ---------------------------------------------------
  
  const hasChanges = computed(() => {
  
    return (
      form.value.username !== originalForm.value.username ||
      form.value.email !== originalForm.value.email ||
      form.value.phone !== originalForm.value.phone
    )
  
  })
  
  
  // ---------------------------------------------------
  // FORM VALIDATION
  // ---------------------------------------------------
  
  const isFormValid = computed(() => {
  
    const username = form.value.username.trim()
    const email = form.value.email.trim()
    const phone = form.value.phone.trim()
  
    const emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/
  
    if (!username || username.length > 80) {
      return false
    }
  
    if (!email || email.length > 120 || !emailPattern.test(email)) {
      return false
    }
  
    if (phone.length > 20) {
      return false
    }
  
    return true
  
  })
  
  
  // ---------------------------------------------------
  // LOAD STAFF PROFILE
  // ---------------------------------------------------
  
  async function loadProfile() {
  
    loading.value = true
    error.value = ''
    success.value = ''
  
    try {
  
      const response = await api.get('/staff/profile')
  
      if (!response.data.staff) {
        throw new Error('Invalid profile response.')
      }
  
      const staff = response.data.staff
  
      profile.value = {
        id: staff.id,
        username: staff.username || '',
        email: staff.email || '',
        phone: staff.phone || '',
        role: staff.role || 'STAFF',
        is_active: Boolean(staff.is_active),
        created_at: staff.created_at || null
      }
  
      // Populate editable fields
      form.value = {
        username: profile.value.username,
        email: profile.value.email,
        phone: profile.value.phone || ''
      }
  
      // Keep a copy for Reset functionality
      originalForm.value = {
        username: form.value.username,
        email: form.value.email,
        phone: form.value.phone
      }
  
    } catch (err) {
  
      console.error('Error loading staff profile:', err)
  
      error.value =
        err.response?.data?.message ||
        err.message ||
        'Could not load your profile. Please try again.'
  
    } finally {
  
      loading.value = false
  
    }
  
  }
  
  
  // ---------------------------------------------------
  // RESET FORM
  // ---------------------------------------------------
  
  function resetForm() {
  
    form.value = {
      username: originalForm.value.username,
      email: originalForm.value.email,
      phone: originalForm.value.phone
    }
  
    error.value = ''
    success.value = ''
  
  }
  
  
  // ---------------------------------------------------
  // SAVE PROFILE
  // ---------------------------------------------------
  
  async function saveProfile() {
  
    if (!hasChanges.value || !isFormValid.value) {
      return
    }
  
    saving.value = true
  
    error.value = ''
    success.value = ''
  
    const payload = {
      username: form.value.username.trim(),
      email: form.value.email.trim(),
      phone: form.value.phone.trim()
    }
  
    try {
  
      const response = await api.put(
        '/staff/profile',
        payload
      )
  
      const updatedStaff = response.data.staff
  
      if (!updatedStaff) {
        throw new Error('Invalid profile update response.')
      }
  
      // Update displayed profile
      profile.value = {
        ...profile.value,
        ...updatedStaff
      }
  
      // Update original form values
      form.value = {
        username: updatedStaff.username || '',
        email: updatedStaff.email || '',
        phone: updatedStaff.phone || ''
      }
  
      originalForm.value = {
        username: form.value.username,
        email: form.value.email,
        phone: form.value.phone
      }
  
      success.value =
        response.data.message ||
        'Profile updated successfully.'
  
    } catch (err) {
  
      console.error('Error updating staff profile:', err)
  
      error.value =
        err.response?.data?.message ||
        'Could not update your profile. Please try again.'
  
    } finally {
  
      saving.value = false
  
    }
  
  }
  
  
  // ---------------------------------------------------
  // FORMAT DATE
  // ---------------------------------------------------
  
  function formatDate(value) {
  
    if (!value) return '—'
  
    const date = new Date(value)
  
    if (Number.isNaN(date.getTime())) {
      return '—'
    }
  
    return date.toLocaleDateString('en-IN', {
      day: '2-digit',
      month: 'short',
      year: 'numeric'
    })
  
  }
  
  
  // ---------------------------------------------------
  // INITIAL LOAD
  // ---------------------------------------------------
  
  onMounted(() => {
    loadProfile()
  })
  </script>
  
  
  <style scoped>
  .profile-page {
    min-height: 100%;
    padding: 32px;
    background: #f8fafc;
  }
  
  
  /* Page Header */
  .page-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 18px;
    margin-bottom: 27px;
  }
  
  .eyebrow {
    margin: 0 0 8px;
    color: #16a34a;
    font-size: 11px;
    font-weight: 750;
    letter-spacing: 1.4px;
  }
  
  .page-header h1 {
    margin: 0;
    color: #111827;
    font-size: 29px;
    font-weight: 750;
  }
  
  .subtitle {
    margin: 8px 0 0;
    color: #6b7280;
    font-size: 13px;
  }
  
  
  /* Refresh Button */
  .refresh-button {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 8px;
    padding: 10px 14px;
    border: 1px solid #d1d5db;
    border-radius: 9px;
    background: #fff;
    color: #374151;
    font-size: 12px;
    font-weight: 650;
    cursor: pointer;
    transition: 0.2s ease;
  }
  
  .refresh-button:hover:not(:disabled) {
    border-color: #22c55e;
    background: #f0fdf4;
    color: #15803d;
  }
  
  button:disabled {
    opacity: 0.6;
    cursor: not-allowed;
  }
  
  
  /* Messages */
  .success-message,
  .error-message {
    display: flex;
    align-items: center;
    gap: 10px;
    margin-bottom: 20px;
    padding: 13px 16px;
    border-radius: 9px;
    font-size: 13px;
  }
  
  .success-message {
    border: 1px solid #bbf7d0;
    background: #f0fdf4;
    color: #15803d;
  }
  
  .error-message {
    border: 1px solid #fecaca;
    background: #fef2f2;
    color: #b91c1c;
  }
  
  .error-message span {
    flex: 1;
  }
  
  .error-message button {
    border: none;
    background: transparent;
    color: #991b1b;
    font-weight: 700;
    cursor: pointer;
  }
  
  
  /* Profile Overview */
  .profile-overview {
    display: flex;
    align-items: center;
    gap: 20px;
    margin-bottom: 23px;
    padding: 25px;
    border: 1px solid #e5e7eb;
    border-radius: 14px;
    background: #fff;
    box-shadow: 0 5px 18px rgba(15, 23, 42, 0.04);
  }
  
  .profile-avatar {
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
    width: 74px;
    height: 74px;
    border-radius: 50%;
    background: #dcfce7;
    color: #15803d;
    font-size: 29px;
    font-weight: 750;
  }
  
  .profile-overview-info {
    flex: 1;
    min-width: 0;
  }
  
  .profile-overview-info h2 {
    margin: 0;
    color: #111827;
    font-size: 21px;
    font-weight: 750;
    overflow-wrap: anywhere;
  }
  
  .profile-overview-info > p {
    margin: 6px 0 12px;
    color: #6b7280;
    font-size: 13px;
    overflow-wrap: anywhere;
  }
  
  .profile-tags {
    display: flex;
    align-items: center;
    flex-wrap: wrap;
    gap: 8px;
  }
  
  .role-badge,
  .account-badge {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    padding: 6px 9px;
    border-radius: 20px;
    font-size: 9px;
    font-weight: 750;
  }
  
  .role-badge {
    background: #eff6ff;
    color: #1d4ed8;
  }
  
  .account-badge.active {
    background: #dcfce7;
    color: #15803d;
  }
  
  .account-badge.inactive {
    background: #fee2e2;
    color: #b91c1c;
  }
  
  .account-badge i {
    font-size: 7px;
  }
  
  .profile-id {
    display: flex;
    flex-direction: column;
    gap: 7px;
    flex-shrink: 0;
    padding-left: 20px;
    border-left: 1px solid #e5e7eb;
  }
  
  .profile-id span {
    color: #9ca3af;
    font-size: 10px;
    font-weight: 750;
    letter-spacing: 1px;
  }
  
  .profile-id strong {
    color: #111827;
    font-size: 18px;
  }
  
  
  /* Main Profile Card */
  .profile-card {
    margin-bottom: 20px;
    padding: 27px;
    border: 1px solid #e5e7eb;
    border-radius: 14px;
    background: #fff;
    box-shadow: 0 5px 18px rgba(15, 23, 42, 0.04);
  }
  
  .section-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 15px;
    margin-bottom: 26px;
    padding-bottom: 19px;
    border-bottom: 1px solid #f1f5f9;
  }
  
  .section-header h2 {
    margin: 0;
    color: #111827;
    font-size: 18px;
    font-weight: 750;
  }
  
  .section-header p {
    margin: 6px 0 0;
    color: #6b7280;
    font-size: 12px;
  }
  
  .section-icon {
    color: #16a34a;
    font-size: 24px;
  }
  
  
  /* Form Grid */
  .form-grid {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 24px 20px;
  }
  
  .form-group {
    display: flex;
    flex-direction: column;
    min-width: 0;
  }
  
  .form-group label {
    margin-bottom: 9px;
    color: #374151;
    font-size: 12px;
    font-weight: 700;
  }
  
  .required {
    color: #dc2626;
  }
  
  .input-wrapper,
  .readonly-field {
    display: flex;
    align-items: center;
    gap: 11px;
    min-height: 46px;
    padding: 0 13px;
    border: 1px solid #d1d5db;
    border-radius: 9px;
    background: #fff;
    color: #9ca3af;
    transition: 0.2s ease;
  }
  
  .input-wrapper:focus-within {
    border-color: #22c55e;
    box-shadow: 0 0 0 3px rgba(34, 197, 94, 0.1);
  }
  
  .input-wrapper > i,
  .readonly-field > i:first-child {
    flex-shrink: 0;
    color: #9ca3af;
    font-size: 15px;
  }
  
  .input-wrapper input {
    width: 100%;
    min-width: 0;
    min-height: 44px;
    border: none;
    outline: none;
    background: transparent;
    color: #111827;
    font: inherit;
    font-size: 13px;
  }
  
  .input-wrapper input:disabled {
    color: #9ca3af;
    cursor: not-allowed;
  }
  
  .form-group > small {
    margin-top: 7px;
    color: #9ca3af;
    font-size: 10px;
    line-height: 1.5;
  }
  
  
  /* Read-only Fields */
  .readonly-field {
    background: #f9fafb;
    color: #6b7280;
    font-size: 13px;
  }
  
  .readonly-lock {
    margin-left: auto;
    font-size: 11px;
    color: #cbd5e1;
  }
  
  
  /* Form Footer */
  .form-footer {
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 18px;
    margin-top: 28px;
    padding-top: 21px;
    border-top: 1px solid #f1f5f9;
  }
  
  .form-note {
    display: inline-flex;
    align-items: flex-start;
    gap: 8px;
    max-width: 440px;
    margin: 0;
    color: #6b7280;
    font-size: 11px;
    line-height: 1.5;
  }
  
  .form-note i {
    flex-shrink: 0;
    color: #16a34a;
    font-size: 15px;
  }
  
  .form-actions {
    display: flex;
    gap: 10px;
  }
  
  .reset-button,
  .save-button {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 8px;
    min-height: 42px;
    padding: 10px 15px;
    border-radius: 8px;
    font: inherit;
    font-size: 12px;
    font-weight: 650;
    cursor: pointer;
    transition: 0.2s ease;
  }
  
  .reset-button {
    border: 1px solid #d1d5db;
    background: #fff;
    color: #374151;
  }
  
  .reset-button:hover:not(:disabled) {
    background: #f3f4f6;
  }
  
  .save-button {
    border: 1px solid #22c55e;
    background: #22c55e;
    color: #fff;
  }
  
  .save-button:hover:not(:disabled) {
    border-color: #16a34a;
    background: #16a34a;
  }
  
  
  /* Security Information */
  .security-card {
    display: flex;
    align-items: flex-start;
    gap: 14px;
    padding: 20px;
    border: 1px solid #dbeafe;
    border-radius: 12px;
    background: #eff6ff;
  }
  
  .security-icon {
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
    width: 42px;
    height: 42px;
    border-radius: 10px;
    background: #dbeafe;
    color: #2563eb;
    font-size: 19px;
  }
  
  .security-card h3 {
    margin: 0;
    color: #1e3a8a;
    font-size: 14px;
    font-weight: 750;
  }
  
  .security-card p {
    margin: 6px 0 0;
    color: #1e40af;
    font-size: 11px;
    line-height: 1.6;
  }
  
  
  /* Loading and Empty States */
  .loading-state,
  .empty-state {
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    min-height: 250px;
    padding: 30px;
    color: #9ca3af;
    text-align: center;
  }
  
  .loading-state > i,
  .empty-state > i {
    margin-bottom: 12px;
    font-size: 34px;
  }
  
  .loading-state p,
  .empty-state p {
    margin: 7px 0 0;
    font-size: 12px;
  }
  
  .empty-state h3 {
    margin: 0;
    color: #374151;
    font-size: 16px;
  }
  
  .loading-icon {
    animation: spin 1s linear infinite;
  }
  
  @keyframes spin {
    to {
      transform: rotate(360deg);
    }
  }
  
  
  /* Responsive */
  @media (max-width: 800px) {
    .profile-page {
      padding: 22px;
    }
  
    .profile-overview {
      flex-wrap: wrap;
    }
  
    .profile-id {
      flex-basis: 100%;
      padding: 14px 0 0;
      border-top: 1px solid #e5e7eb;
      border-left: none;
    }
  }
  
  @media (max-width: 600px) {
    .profile-page {
      padding: 17px;
    }
  
    .page-header h1 {
      font-size: 24px;
    }
  
    .profile-card {
      padding: 19px;
    }
  
    .profile-overview {
      align-items: flex-start;
      gap: 14px;
      padding: 18px;
    }
  
    .profile-avatar {
      width: 57px;
      height: 57px;
      font-size: 23px;
    }
  
    .profile-overview-info h2 {
      font-size: 18px;
    }
  
    .form-grid {
      grid-template-columns: 1fr;
      gap: 20px;
    }
  
    .form-footer {
      align-items: flex-start;
      flex-direction: column;
    }
  
    .form-actions {
      width: 100%;
    }
  
    .reset-button,
    .save-button {
      flex: 1;
    }
  }
  </style>