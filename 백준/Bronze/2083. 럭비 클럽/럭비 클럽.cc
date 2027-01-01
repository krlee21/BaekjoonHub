#include <iostream>
#include <string>

using namespace std;

int main() {
    string name;
    int age, weight;

    while (true) {
        cin >> name >> age >> weight;
        
        // 입력의 끝 체크
        if (name == "#" && age == 0 && weight == 0)
            break;

        // 분류
        string category = (age > 17 || weight >= 80) ? "Senior" : "Junior";

        // 출력
        cout << name << " " << category << endl;
    }

    return 0;
}