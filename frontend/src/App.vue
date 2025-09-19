<template>
  <div>
    <h2>Login</h2>
    <input v-model="username" placeholder="Username" />
    <input v-model="password" type="password" placeholder="Password" />
    <button @click="login">Login</button>
    <div v-if="loggedIn">
      <h2>Query</h2>
      <input v-model="question" placeholder="Ask a question..." />
      <button @click="query">Submit</button>
      <p>{{ answer }}</p>
    </div>
  </div>
</template>

<script>
import axios from 'axios';
export default {
  data() {
    return {
      username: '',
      password: '',
      loggedIn: false,
      question: '',
      answer: ''
    };
  },
  methods: {
    async login() {
      // Simple login simulation
      this.loggedIn = true;
    },
    async query() {
      const res = await axios.post(
        'http://localhost:8000/query',
        { question: this.question },
        {
          auth: {
            username: this.username,
            password: this.password
          }
        }
      );
      this.answer = res.data.answer;
    }
  }
};
</script>
