import React, { useState } from 'react';
import Layout from '@theme/Layout';
import clsx from 'clsx';
import styles from './auth.module.css';

export default function Auth() {
  const [isLogin, setIsLogin] = useState(true);
  const [formData, setFormData] = useState({
    email: '',
    name: '',
    password: '',
    background: '',
    preferences: ''
  });
  const [error, setError] = useState('');
  const [success, setSuccess] = useState('');
  const [isLoading, setIsLoading] = useState(false);

  const handleInputChange = (e) => {
    const { name, value } = e.target;
    setFormData(prev => ({
      ...prev,
      [name]: value
    }));
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError('');
    setSuccess('');
    setIsLoading(true);

    try {
      const endpoint = isLogin ? 'http://localhost:8000/auth/login' : 'http://localhost:8000/auth/register';
      const requestBody = isLogin
        ? { email: formData.email, password: formData.password }
        : {
            email: formData.email,
            name: formData.name,
            password: formData.password,
            background: formData.background,
            preferences: formData.preferences
          };

      const response = await fetch(endpoint, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(requestBody)
      });

      if (!response.ok) {
        const errorData = await response.json().catch(() => ({}));
        throw new Error(errorData.detail || `API error: ${response.status}`);
      }

      const result = await response.json();
      setSuccess(isLogin ? 'Login successful!' : 'Registration successful!');

      // In a real app, you would store the token and redirect
      console.log('Auth result:', result);

      // Reset form after successful registration
      if (!isLogin) {
        setFormData({
          email: '',
          name: '',
          password: '',
          background: '',
          preferences: ''
        });
      }
    } catch (err) {
      console.error('Auth error:', err);
      setError(`Authentication failed: ${err.message}. Make sure the backend server is running on port 8000.`);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <Layout title={isLogin ? "Login" : "Register"} description="User authentication for the AI textbook">
      <div className="container margin-vert--lg">
        <div className="row">
          <div className="col col--6 col--offset-3">
            <div className="card">
              <div className="card__header">
                <h2>{isLogin ? "Login to Your Account" : "Create an Account"}</h2>
              </div>
              <div className="card__body">
                {error && (
                  <div className="alert alert--danger margin-bottom--md">
                    <p>{error}</p>
                    <p><small>Hint: Make sure the backend server is running on http://localhost:8000</small></p>
                  </div>
                )}

                {success && (
                  <div className="alert alert--success margin-bottom--md">
                    <p>{success}</p>
                  </div>
                )}

                <form onSubmit={handleSubmit}>
                  {!isLogin && (
                    <div className="margin-bottom--md">
                      <label htmlFor="name" className="form-label">Full Name</label>
                      <input
                        type="text"
                        id="name"
                        name="name"
                        value={formData.name}
                        onChange={handleInputChange}
                        className="form-control"
                        placeholder="Enter your full name"
                        required={!isLogin}
                      />
                    </div>
                  )}

                  <div className="margin-bottom--md">
                    <label htmlFor="email" className="form-label">Email</label>
                    <input
                      type="email"
                      id="email"
                      name="email"
                      value={formData.email}
                      onChange={handleInputChange}
                      className="form-control"
                      placeholder="Enter your email"
                      required
                    />
                  </div>

                  <div className="margin-bottom--md">
                    <label htmlFor="password" className="form-label">Password</label>
                    <input
                      type="password"
                      id="password"
                      name="password"
                      value={formData.password}
                      onChange={handleInputChange}
                      className="form-control"
                      placeholder="Enter your password"
                      required
                    />
                  </div>

                  {!isLogin && (
                    <>
                      <div className="margin-bottom--md">
                        <label htmlFor="background" className="form-label">Background</label>
                        <select
                          id="background"
                          name="background"
                          value={formData.background}
                          onChange={handleInputChange}
                          className="form-control"
                        >
                          <option value="">Select your background</option>
                          <option value="beginner">Beginner</option>
                          <option value="intermediate">Intermediate</option>
                          <option value="advanced">Advanced</option>
                          <option value="expert">Expert</option>
                        </select>
                      </div>

                      <div className="margin-bottom--md">
                        <label htmlFor="preferences" className="form-label">Learning Preferences</label>
                        <select
                          id="preferences"
                          name="preferences"
                          value={formData.preferences}
                          onChange={handleInputChange}
                          className="form-control"
                        >
                          <option value="">Select learning preferences</option>
                          <option value="visual">Visual Learner</option>
                          <option value="text">Text-based</option>
                          <option value="hands-on">Hands-on</option>
                          <option value="theoretical">Theoretical</option>
                        </select>
                      </div>
                    </>
                  )}

                  <button
                    type="submit"
                    className="button button--primary button--block margin-bottom--sm"
                    disabled={isLoading}
                  >
                    {isLoading ? (isLogin ? 'Logging in...' : 'Registering...') : (isLogin ? "Login" : "Register")}
                  </button>
                </form>

                <div className="text--center">
                  <button
                    onClick={() => {
                      setIsLogin(!isLogin);
                      setError('');
                      setSuccess('');
                    }}
                    className="button button--link"
                  >
                    {isLogin ? "Need an account? Register" : "Already have an account? Login"}
                  </button>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </Layout>
  );
}