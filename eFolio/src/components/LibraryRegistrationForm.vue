<template>
  <div class="container mt-5">
      <div class="row">
          <div class="col-md-8 offset-md-2">
              <h1 class="text-center"> User Information Form</h1>
              <from @submit.prevent="submitForm">
                  <div class ="row mb-3">
                      <div class="col-md-6">
                          <label for="username" class="from-label">Username</label>
                          <input type="text" class="from-control" id="username" v-model="formData.username">
                      </div>
                      <div class="col-md-6">
                        <label for="password" class="form-label">Password</label>
                        <input type="password" class="form-control" id="password" v-model="formData.password">
                      </div>
                  </div>
                  <div class="row mb-3">
                    <div class="col-md-6">
                      <div class="form-check">
                        <input type="checkbox" class="form-check-input">
                        id="isAustralian"
                          
    <h1>User Information Form / Credentials</h1>

    <form>
      <label for="username">Username:</label><br>
      <input type="text" id="username" name="username"><br>

      <label for="password">Password:</label><br>
      <input type="password" id="password" name="password"><br>

      <label for="isAustralian">Australian Resident?</label><br>
      <input type="checkbox" id="isAustralian" name="isAustralian"><br>

      <label for="reason">Reason For Joining:</label><br>
      <textarea id="reason" name="reason" rows="3"></textarea><br>

      <label for="gender">Gender</label><br>
      <select id="gender">
        <option value="female">Female</option>
        <option value="male">Male</option>
        <option value="other">Other</option>
      </select>
    </form>
  </div>
</template>
<script setup>
// Our logic will go here
</script>

<style scoped>
 /* Our logic will go here */
</style>