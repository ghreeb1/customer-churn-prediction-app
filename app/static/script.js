// static/script.js

document.addEventListener('DOMContentLoaded', () => {
    // الحصول على عناصر النموذج والنتيجة
    const churnForm = document.getElementById('churnForm');
    const resultContainer = document.getElementById('result-container-js');

    // إضافة مستمع لحدث إرسال النموذج
    churnForm.addEventListener('submit', async (event) => {
        // منع السلوك الافتراضي للنموذج (إعادة تحميل الصفحة)
        event.preventDefault();

        // مسح النتائج السابقة
        resultContainer.innerHTML = '';

        // إنشاء كائن FormData من النموذج
        const formData = new FormData(churnForm);
        
        try {
            // إرسال طلب POST باستخدام Fetch API
            const response = await fetch('/predict', {
                method: 'POST',
                body: new URLSearchParams(formData), // ترميز بيانات النموذج
            });

            // تحويل الرد إلى JSON
            const result = await response.json();
            
            if (!response.ok) {
                // إذا كان هناك خطأ في الخادم
                throw new Error(result.error || 'An unexpected error occurred.');
            }

            // تحديد النص والتنسيق بناءً على النتيجة
            const predictionClass = result.prediction === 'Yes' ? 'churn' : 'no-churn';
            const predictionText = result.prediction === 'Yes' ? 'Customer is likely to churn' : 'Customer is likely to stay';

            // إنشاء HTML الخاص بالنتيجة
            const resultHtml = `
                <div class="result-container">
                    <h2>Prediction Result</h2>
                    <div class="prediction ${predictionClass}">
                        <p class="prediction-text">${predictionText}</p>
                        <p class="probability">Confidence: ${result.confidence}</p>
                    </div>
                </div>
            `;
            
            // عرض النتيجة في الصفحة
            resultContainer.innerHTML = resultHtml;

        } catch (error) {
            // عرض أي خطأ يحدث أثناء العملية
             const errorHtml = `
                <div class="result-container">
                    <h2>An Error Occurred</h2>
                    <div class="prediction churn">
                        <p class="prediction-text">${error.message}</p>
                    </div>
                </div>
            `;
            resultContainer.innerHTML = errorHtml;
        }
    });
});