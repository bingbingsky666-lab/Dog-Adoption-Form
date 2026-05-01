from flask import Flask, render_template_string, request, jsonify

app = Flask(__name__)

# 纯英文HTML5表单模板，完全兼容VS Code运行
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Dog Adoption Application</title>
    <style>
        body { font-family: Arial, sans-serif; max-width: 700px; margin: 2rem auto; padding: 0 1rem; }
        .form-group { margin: 1.2rem 0; }
        label { display: block; margin-bottom: 0.4rem; font-weight: bold; }
        input, select, textarea { width: 100%; padding: 0.6rem; border: 1px solid #ccc; border-radius: 4px; box-sizing: border-box; }
        button { background: #2563eb; color: white; padding: 0.8rem 1.5rem; border: none; border-radius: 4px; cursor: pointer; }
        button:hover { background: #1d4ed8; }
    </style>
</head>
<body>
    <h2>Dog Adoption Application (HTML5 Effective Input Design)</h2>
    <form id="adoptionForm">
        <!-- 1. Personal Information -->
        <div class="form-group">
            <label>Full Name</label>
            <input type="text" placeholder="Enter your full name" required>
        </div>

        <div class="form-group">
            <label>Phone Number</label>
            <input type="tel" placeholder="Enter 11-digit phone number" required>
        </div>

        <div class="form-group">
            <label>Email Address</label>
            <input type="email" placeholder="example@email.com" required>
        </div>

        <!-- 2. Housing Information -->
        <h3>Housing Information</h3>
        <div class="form-group">
            <label>City</label>
            <input type="text" list="cityList" placeholder="Start typing your city">
            <datalist id="cityList">
                <option value="Sydney">
                <option value="Melbourne">
                <option value="Brisbane">
                <option value="Perth">
            </datalist>
        </div>

        <div class="form-group">
            <label>Housing Type</label>
            <select>
                <option value="">Select housing type</option>
                <option value="apartment">Apartment</option>
                <option value="house">House with yard</option>
                <option value="townhouse">Townhouse</option>
            </select>
        </div>

        <!-- 3. Pet Experience -->
        <h3>Pet Experience</h3>
        <div class="form-group">
            <label>Have you owned pets before?</label>
            <input type="radio" name="experience" value="yes" id="expYes">
            <label for="expYes" style="display: inline; font-weight: normal; margin-right: 1rem;">Yes</label>
            <input type="radio" name="experience" value="no" id="expNo">
            <label for="expNo" style="display: inline; font-weight: normal;">No</label>
        </div>

        <div class="form-group" id="experienceDetails" style="display: none;">
            <label>Please describe your experience with dogs</label>
            <textarea rows="3" placeholder="E.g. breed, how long you owned them"></textarea>
        </div>

        <div class="form-group">
            <label>Preferred Dog Size</label>
            <input type="checkbox" id="small" name="size" value="small">
            <label for="small" style="display: inline; font-weight: normal; margin-right: 1rem;">Small (under 10kg)</label>
            <input type="checkbox" id="medium" name="size" value="medium">
            <label for="medium" style="display: inline; font-weight: normal; margin-right: 1rem;">Medium (10-20kg)</label>
            <input type="checkbox" id="large" name="size" value="large">
            <label for="large" style="display: inline; font-weight: normal;">Large (over 20kg)</label>
        </div>

        <div class="form-group">
            <label>Adoption Reason</label>
            <textarea rows="4" placeholder="Why do you want to adopt a dog?"></textarea>
        </div>

        <button type="submit">Submit Application</button>
    </form>

    <!-- Dynamic behavior (matches your "Dynamic Web Pages / Ajax" concepts) -->
    <script>
        document.querySelectorAll('input[name="experience"]').forEach(radio => {
            radio.addEventListener('change', function() {
                const details = document.getElementById('experienceDetails');
                details.style.display = this.value === 'yes' ? 'block' : 'none';
            });
        });

        document.getElementById('adoptionForm').addEventListener('submit', function(e) {
            e.preventDefault();
            alert('Application submitted successfully! (Demo only)');
        });
    </script>
</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)

# Example of Ajax-style validation endpoint
@app.route('/api/validate-phone', methods=['POST'])
def validate_phone():
    data = request.get_json()
    phone = data.get('phone', '')
    is_valid = len(phone) == 11 and phone.isdigit()
    return jsonify({"valid": is_valid})

if __name__ == '__main__':
    app.run(debug=True)