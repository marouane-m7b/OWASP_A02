package ma.enset.security_a02;

import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
@RequestMapping("/api")
public class DemoController {

    @GetMapping("/hello")
    public String hello() {
        return "Application OWASP A02";
    }

    @GetMapping("/error-demo")
    public String errorDemo() {
        throw new IllegalStateException("Erreur interne de demonstration");
    }
}
